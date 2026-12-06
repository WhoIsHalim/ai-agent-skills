# Building tool servers and integrations (including MCP)

Applies when you expose a backend to AI agents as a Model Context Protocol (MCP) server, or consume a third-party API on an agent's behalf.

Everything in the SDK section was checked against the official TypeScript SDK documentation and the transport section of the specification on 2026-12-06. Where a fact is about a specific version, the version is named. This is a guide, not a specification: the specification wins.

## Contents

1. The version reality check, before anything else
2. Transport: choose it from the deployment, not from taste
3. Designing tools an agent can actually use
4. Errors: the part that decides whether an agent can recover
5. Payload budget and pagination
6. Authentication and authorization
7. A worked server, v2
8. Evaluating a tool server
9. Consuming third-party APIs on an agent's behalf
10. Migrating a v1 server: the parts the codemod leaves to you
11. Before you ship
Sources

## 1. The version reality check, before anything else

Most MCP material you will find online describes the v1 SDK. Two things changed and both change your code.

| Fact | v1 (older) | v2 (current) | Why it matters |
|---|---|---|---|
| Package | `@modelcontextprotocol/sdk` | `@modelcontextprotocol/server`, `@modelcontextprotocol/client`, plus `@modelcontextprotocol/core` for wire schemas | Import paths in every tutorial you find are v1 paths |
| Tool registration | `server.tool(name, description, shape, handler)` | `server.registerTool(name, { title, description, inputSchema, outputSchema, annotations }, handler)` | The config object is where descriptions, schemas and hints live now |
| Entry point | `server.connect(new StdioServerTransport())` | `serveStdio(() => createServer())`, or `createMcpHandler(factory)` for HTTP | The old form serves 2025-era clients only; a client pinned to the 2026-07-28 revision cannot connect to it |
| Schema library | Zod, wrapped by the SDK | Standard Schema: Zod v4, Valibot, ArkType or compatible | `zod/v4` import path, not `zod` |
| Runtime | Node 18 common | Node 20+, ESM-first with a CommonJS build | A Node 18 server is a support problem before it is a protocol problem |

There is a codemod for the mechanical part: `npx @modelcontextprotocol/codemod@latest v1-to-v2 .`. It renames packages, rewrites `.tool()` to `registerTool`, and wraps raw Zod shapes in `z.object()`. It does not decide which spec revision you serve, and it does not touch header access, error-code branching or namespace schema imports. Those are judgment calls, listed in section 10.

The decision that costs the most to get wrong: a v2 server that still calls `server.connect(new StdioServerTransport())` looks fine, passes your manual test with an old client, and is invisible to a current host. If you are building today, use `serveStdio` or `createMcpHandler`.

## 2. Transport: choose it from the deployment, not from taste

| Transport | Use when | What you take on |
|---|---|---|
| stdio | The server runs on the user's machine, launched by the host (a CLI, an editor plugin, a local tool) | No network surface, no auth layer of your own, one process per client |
| Streamable HTTP | The server is a service behind your existing infrastructure, several clients, or a hosted product | Sessions, `Origin` validation, auth, rate limits, request size limits |
| Framework middleware (`@modelcontextprotocol/express`, `-hono`, `-fastify`, `-node`) | You already run Express, Hono, Fastify or raw Node and want MCP routes beside your API | Same as Streamable HTTP, plus one important default: `createMcpHandler` does not validate `Host` or `Origin` |

The specification requires servers on Streamable HTTP to validate the `Origin` header to prevent DNS rebinding, and to bind to localhost rather than all interfaces when the server is local. The framework helpers ship host and origin validation for exactly this reason. If you hand-roll the handler, mount that validation in front of it yourself. A local MCP server with no `Origin` check is a remote code execution surface reachable from any web page the user visits.

Session management: the server may assign a session id in `Mcp-Session-Id` at initialization. It must be cryptographically random, visible ASCII only, and treated as a bearer credential: bind it to the authenticated principal, expire it, and never log it.

## 3. Designing tools an agent can actually use

The tool list is a prompt. It is the only thing the model reads before it decides what to call, and it competes for a small budget.

**Names.** `verb_noun`, prefixed by the domain when a host loads several servers: `search_orders`, `get_order`, `create_invoice`, `cancel_subscription`. A name like `getData` or `doThing` forces the model to read the description to guess, which is where wrong calls come from. Keep one verb vocabulary across the server; do not mix `fetch_`, `get_` and `retrieve_` for the same operation.

**Descriptions.** Say what it does, when to use it, when to use something else, and what comes back. The sentence that earns its place is the disambiguating one: "Use this before `get_order` when you do not already know an order id." Two tools whose descriptions could be swapped are one tool with a bad interface.

**Schemas.** Every field gets a `.describe()`. Closed sets are `z.enum([...])`, never a free string. Numbers get `.min()` and `.max()`. Defaults are stated in the schema, not in the handler. Mark optional fields `.optional()` rather than accepting empty strings.

**Structured output.** In v2, declare `outputSchema` and return the matching value as `structuredContent`. The SDK then checks the callback against the schema at compile time: a wrong field, a missing field, a string where a number belongs, or a successful result with no `structuredContent` is a TypeScript error. It also validates at runtime before the result leaves the server, which covers `as` casts and constraints TypeScript cannot express such as `.min()` or `.refine()`. With a typed `outputSchema` you may omit `content`; the server then sends the JSON as one text block so clients that ignore `structuredContent` still see the result.

**Annotations** are hints for the client and never change execution. Set them honestly; a host may use them to decide what needs a confirmation step.

| Annotation | Set it when | The failure if you lie |
|---|---|---|
| `readOnlyHint: true` | The tool cannot change state | A host may skip confirmation for a tool that writes |
| `destructiveHint: true` | The tool can destroy or overwrite data | A host may auto-approve a delete |
| `idempotentHint: true` | Repeating the call with the same arguments is safe | The client retries and double-charges |
| `openWorldHint` | The tool reaches outside your system | A client under-trusts a safe local read |

**Fewer, better tools.** Mirroring every REST endpoint produces forty tools the model chooses between badly. Prefer five workflow tools that each do a complete job, and keep a couple of low-level escape hatches for the cases the workflows do not cover.

## 4. Errors: the part that decides whether an agent can recover

There are two different failures and they need different shapes.

1. **Schema rejection.** The arguments do not fit the schema. In v2 the SDK returns an ordinary tool result with `isError: true` and the validation message, before your handler runs. Do not catch this, do not re-validate by hand.
2. **Domain failure.** The arguments were valid and the work failed: not found, conflict, upstream down, insufficient permission. Return a result, do not throw.

```ts
type ToolError = { code: string; message: string; retryable: boolean };

const fail = (e: ToolError) => ({
  content: [{ type: 'text' as const, text: JSON.stringify({ error: e }) }],
  isError: true,
});
```

Why a shape rather than a string: the model's next action depends on it. `retryable: true` invites a retry with backoff; `retryable: false` invites a different plan or a question to the user. A raw `throw new Error(await res.text())` gives the model an upstream stack trace and no decision. Name codes after what happened, not after the HTTP status: `not_found`, `conflict`, `rate_limited`, `upstream_unavailable`, `unauthenticated`, `forbidden`. Keep the upstream status in the message for your own debugging, not in the code.

One rule that saves a review later: never let an error message echo a token, a full request body, or a SQL statement. Tool output is shown to a model and often logged.

## 5. Payload budget and pagination

A tool result lands in a context window. Two limits to design against:

- **Request size.** The transport's `maxRequestBodySize` defaults to 4 MiB. If a tool takes a list, also set `maxToolInputElements`: when a call exceeds it, the call comes back as an `isError: true` result naming the limit, before the schema runs, and the server keeps serving other calls. Pick it above the largest legitimate call, not at it.
- **Response size.** Every list tool takes `limit` and `cursor`. Cap `limit` in the handler with `Math.min(limit, MAX)` so a model that asks for 10,000 gets the cap, and return `next_cursor` or `null` explicitly so the model knows whether to page.

| Tool shape | What it must have |
|---|---|
| Search or list | `limit` with a hard cap, `cursor`, a total or `has_more` flag |
| Single record | A stable id, and a `not_found` error rather than an empty object |
| Bulk write | An idempotency key derived from the request, and a per-item result |
| Anything returning free text | Truncation with a marker, and a way to fetch the rest |

A list tool with no cursor is the most common MCP defect in the wild: it works in a demo with twelve rows and blows the context window in production.

## 6. Authentication and authorization

Three models, and mixing them is how servers end up open.

| Model | When | Implementation |
|---|---|---|
| stdio, local user | The process runs as the user | The OS identity is the authorization; still scope file access to what the tool needs |
| Token passthrough | The host already holds the user's token for your API | Verify the token on every call, check audience and expiry, never accept a token from a tool argument |
| OAuth resource server | A hosted server acting for many users | Publish resource metadata, validate the access token, map the subject to your own authorization model |

Rules that hold in all three:

- Authorize **each call**, not the session. A session that was allowed to read order 42 is not allowed to read order 43 because the model asked.
- Treat every tool argument as untrusted input. It is model output. Validate, encode, and check ownership server-side.
- Destructive or money-bearing tools need a confirmation path, and the description should say so: "call it only when the user asked for an invoice in this conversation".
- Rate limit per principal, and log every call with the principal, the tool, the argument digest and the outcome. Without that log you cannot answer "what did the agent do".

## 7. A worked server, v2

Trimmed to the shape that matters. This is the pattern the checks in `benchmarks/before-after/case-02-mcp-server` verify.

```ts
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const MAX_LIMIT = 50;

function createServer() {
  const server = new McpServer({ name: 'orders', version: '1.0.0' });

  server.registerTool(
    'search_orders',
    {
      title: 'Search orders',
      description:
        'Find orders by customer and status. Use before get_order when you do not already know an order id. Returns one page plus next_cursor.',
      inputSchema: z.object({
        customer: z.string().min(1).describe('Customer id or exact email.'),
        status: z.enum(['pending', 'paid', 'refunded', 'cancelled']).optional()
          .describe('Only orders in this state.'),
        limit: z.number().int().min(1).max(MAX_LIMIT).default(20).describe('Page size, at most 50.'),
        cursor: z.string().optional().describe('next_cursor from a previous page.'),
      }),
      outputSchema: z.object({
        orders: z.array(z.object({ id: z.string(), status: z.string(), total_cents: z.number() })),
        next_cursor: z.string().nullable(),
      }),
      annotations: { readOnlyHint: true, idempotentHint: true },
    },
    async ({ customer, status, limit, cursor }, ctx) => {
      const auth = requireAuth(ctx);            // throws a ToolError shape, never a bare Error
      const page = await api.searchOrders(auth, {
        customer, status, limit: Math.min(limit, MAX_LIMIT), cursor,
      });
      return {
        content: [{ type: 'text', text: `${page.orders.length} orders` }],
        structuredContent: { orders: page.orders, next_cursor: page.next_cursor ?? null },
      };
    },
  );

  server.registerTool(
    'create_invoice',
    {
      title: 'Create invoice',
      description:
        'Create an invoice for an existing order. Writes money-bearing records: call only when the user asked for an invoice in this conversation.',
      inputSchema: z.object({
        order_id: z.string().min(1).describe('Order to invoice.'),
        due_days: z.number().int().min(0).max(120).default(14).describe('Days until due.'),
      }),
      annotations: { destructiveHint: false, idempotentHint: true },
    },
    async ({ order_id, due_days }, ctx) => {
      const auth = requireAuth(ctx);
      const res = await api.createInvoice(auth, order_id, { due_days }, { idempotencyKey: order_id });
      if (!res.ok) return fail(res.error);
      return { content: [{ type: 'text', text: JSON.stringify(res.invoice) }] };
    },
  );

  return server;
}

serveStdio(createServer);
```

Three details worth copying: `createServer` is a factory, so each connection gets its own server instance; the handler returns `structuredContent` matching `outputSchema` and a short human-readable `content` beside it; the auth check happens inside the handler, per call, against the connection context and not against an argument.

For HTTP, the same factory goes to `createMcpHandler(createServer)` behind your framework, with `Host` and `Origin` validation mounted in front of it.

## 8. Evaluating a tool server

A tool server is not done when a call succeeds in the Inspector. It is done when a model can complete real tasks with it.

1. **Write 10-20 questions with verifiable answers** drawn from real usage: "which orders for customer X are still pending, and what is the total?", "invoice the two oldest paid orders for customer Y". Each has one checkable answer.
2. **Run them with a real client** and record the full trace: tools called, arguments, steps, tokens, latency, and whether the final answer was correct.
3. **Score four things separately**, because they fail for different reasons:

| Metric | What a bad score tells you |
|---|---|
| Task success | The tool set or the descriptions do not cover the job |
| Tool selection accuracy | Names or descriptions are ambiguous |
| Argument validity | Schema descriptions are missing or misleading |
| Steps and tokens per task | The tools are too granular; the model is chaining six calls to do one job |

4. **Fix descriptions before code.** In practice most failures are the model choosing the wrong tool or passing the wrong argument shape, both of which are prompt-surface problems, not logic problems.
5. **Keep the set as a regression test.** Add a case every time a user reports a wrong call. Re-run it whenever a description or schema changes, because those are the changes that silently break agents.

## 9. Consuming third-party APIs on an agent's behalf

- Wrap calls in one client: timeouts on every call, retries only on safe methods, typed errors, and a request id you can hand to the vendor's support.
- Respect `Retry-After` and the published rate limits; queue rather than burst, because an agent retry loop is a load test you did not plan.
- Pin the API version and watch the deprecation feed. An agent cannot notice that a field changed meaning.
- Mock the API in tests and keep one contract test against the real sandbox, so a schema drift is a red test rather than a wrong answer in production.
- Treat everything the API returns as untrusted text. If you feed it to a model, it is prompt input, and it can contain instructions.

## 10. Migrating a v1 server: the parts the codemod leaves to you

1. Node 20 and the ESM/CJS decision.
2. Which spec revision you serve: `serveStdio` or `createMcpHandler` for the 2026-07-28 revision, the old transport if you must keep 2025-era clients, and `isLegacyRequest` routing if you serve both.
3. `Host` and `Origin` validation in front of `createMcpHandler`, which does not check either.
4. Header access: the old header object became a `Headers`-style interface, so `.get()` instead of bracket access in several places.
5. Error-code branching: `StreamableHTTPError` became `SdkHttpError`, and deciding which code a catch matches is a judgment call per site.
6. Namespace schema imports from `types.js`: re-import from `@modelcontextprotocol/core` by hand.
7. Removed features: the experimental tasks feature was removed, so any handler registered for it needs a real replacement, not a rename.

Run the codemod, then work this list, then re-run your evaluation set. The evaluation is what tells you the migration did not quietly change behavior.

## 11. Before you ship

- Tool names are `verb_noun` and read as tasks, not endpoints.
- Every field has a description; every closed set is an enum; every number has bounds.
- `outputSchema` and `structuredContent` are set for tools whose result an agent must act on.
- Errors return `{ code, message, retryable }` with `isError: true`; nothing throws a raw string at the model.
- Every list tool has `limit` with a hard cap and `cursor`.
- Every call is authorized; no tool argument is trusted for identity.
- `Origin` validation is in front of any HTTP transport, and the server binds to localhost when it is local.
- An evaluation set of 10-20 real questions exists, with a recorded pass rate and a trace per failure.
- The README of the server states the spec revision it serves and the SDK major version it needs.

## Sources

- TypeScript SDK v2 landing page and tool reference, read 2026-12-06: https://ts.sdk.modelcontextprotocol.io/v2/ and https://ts.sdk.modelcontextprotocol.io/v2/servers/tools
- v1 to v2 upgrade guide, read 2026-12-06: https://ts.sdk.modelcontextprotocol.io/v2/migration/upgrade-to-v2.html
- SDK README (package split, Standard Schema, minimal server), read 2026-12-06: https://github.com/modelcontextprotocol/typescript-sdk
- MCP specification, transports (Origin validation, session ids), read 2026-12-06: https://modelcontextprotocol.io/specification/2025-06-18/basic/transports
