# Building tool servers and integrations (including MCP)

Applies when you expose your backend to AI agents, for example as a Model Context Protocol (MCP) server, or consume a third-party API.

## Design tools for agents, not just humans
- Name tools by task (`search_orders`, `create_invoice`), with a consistent prefix per service.
- Description states what it does, when to use it, and what it returns. Agents choose tools from these words.
- Input schemas are strict and typed, with descriptions and examples. Use enums for closed sets.
- Return the data the agent needs, concisely, with stable identifiers. Support filtering and pagination so responses fit in a context window.
- Make errors instructive: what failed and what to try next.
- Mark read-only, destructive, and idempotent behavior where the protocol allows annotations.
- Prefer a few well-designed workflow tools over mirroring every endpoint, but keep low-level tools for flexibility.

## Process
1. **Study** the protocol specification and the SDK for your language. Read the API you are wrapping end to end.
2. **Plan** the tool list, auth, and error model.
3. **Implement** shared helpers first (HTTP client, auth, pagination, error mapping), then tools.
4. **Test** with the protocol inspector and real calls. Check schemas, errors, and large responses.
5. **Evaluate:** write realistic multi-step questions with verifiable answers and check an agent can solve them with your tools. Iterate on descriptions, not just code.

## Security
- Authenticate the client and authorize each tool call server-side.
- Treat all tool arguments as untrusted input. Validate and encode.
- Require confirmation for destructive or costly actions. Log every call.
- Never return secrets in tool output. Remember that tool output can itself contain hostile text; clients must treat it as data.
- Rate limit per client.

## Consuming third-party APIs
Wrap calls in a client with timeouts, retries on safe methods, and typed errors. Record request ids for support. Respect rate limits and `Retry-After`. Pin the API version and watch deprecation notices. Mock the API in tests and keep one contract test against the real sandbox.
