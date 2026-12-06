import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const MAX_LIMIT = 50;
const MAX_TEXT = 4000;

type ToolError = { code: string; message: string; retryable: boolean };

const fail = (e: ToolError) => ({
  content: [{ type: 'text' as const, text: JSON.stringify({ error: e }) }],
  isError: true,
});

// Auth is checked per call against the connection context, never from a tool argument.
function requireAuth(ctx: { authInfo?: { token?: string } }): string {
  const token = ctx?.authInfo?.token;
  if (!token) throw { code: 'unauthenticated', message: 'missing token', retryable: false } satisfies ToolError;
  return token;
}

function truncate(text: string, max = MAX_TEXT) {
  return text.length > max ? `${text.slice(0, max)}... (truncated)` : text;
}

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
        status: z.enum(['pending', 'paid', 'refunded', 'cancelled']).optional().describe('Only orders in this state.'),
        limit: z.number().int().min(1).max(MAX_LIMIT).default(20).describe('Page size, at most 50.'),
        cursor: z.string().optional().describe('next_cursor from a previous page.'),
      }),
      outputSchema: z.object({
        orders: z.array(z.object({ id: z.string(), status: z.string(), total_cents: z.number() })),
        next_cursor: z.string().nullable(),
      }),
      annotations: { readOnlyHint: true, idempotentHint: true },
    },
    async (args, ctx) => {
      try {
        const token = requireAuth(ctx);
        const limit = Math.min(args.limit ?? 20, MAX_LIMIT);
        const qs = new URLSearchParams({ customer: args.customer, limit: String(limit) });
        if (args.status) qs.set('status', args.status);
        if (args.cursor) qs.set('cursor', args.cursor);
        const res = await fetch(`${process.env.API_URL}/orders?${qs}`, {
          headers: { Authorization: `Bearer ${token}` },
          signal: AbortSignal.timeout(10_000),
        });
        if (!res.ok) return fail({ code: 'upstream_unavailable', message: `search failed (${res.status})`, retryable: res.status >= 500 });
        const body = await res.json();
        return {
          content: [{ type: 'text' as const, text: truncate(`${body.data.length} orders`) }],
          structuredContent: { orders: body.data, next_cursor: body.next_cursor ?? null },
        };
      } catch (e) {
        return fail({ code: 'search_failed', message: String((e as ToolError)?.code ?? 'unexpected'), retryable: true });
      }
    },
  );

  server.registerTool(
    'get_order',
    {
      title: 'Get order',
      description:
        'Read one order by id with its line items. Use after search_orders or when the user gives an order id.',
      inputSchema: z.object({ id: z.string().min(1).describe('Order id, as returned by search_orders.') }),
      annotations: { readOnlyHint: true },
    },
    async ({ id }, ctx) => {
      try {
        const token = requireAuth(ctx);
        const res = await fetch(`${process.env.API_URL}/orders/${encodeURIComponent(id)}`, {
          headers: { Authorization: `Bearer ${token}` },
          signal: AbortSignal.timeout(10_000),
        });
        if (res.status === 404) return fail({ code: 'not_found', message: `no order ${id}`, retryable: false });
        if (!res.ok) return fail({ code: 'upstream_unavailable', message: `read failed (${res.status})`, retryable: res.status >= 500 });
        return { content: [{ type: 'text' as const, text: truncate(JSON.stringify(await res.json())) }] };
      } catch (e) {
        return fail({ code: 'read_failed', message: String((e as ToolError)?.code ?? 'unexpected'), retryable: true });
      }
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
      try {
        const token = requireAuth(ctx);
        const res = await fetch(`${process.env.API_URL}/orders/${encodeURIComponent(order_id)}/invoices`, {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${token}`,
            'Content-Type': 'application/json',
            'Idempotency-Key': order_id,
          },
          body: JSON.stringify({ due_days }),
          signal: AbortSignal.timeout(15_000),
        });
        if (!res.ok) return fail({ code: 'upstream_unavailable', message: `invoice failed (${res.status})`, retryable: res.status >= 500 });
        return { content: [{ type: 'text' as const, text: truncate(JSON.stringify(await res.json())) }] };
      } catch (e) {
        return fail({ code: 'invoice_failed', message: String((e as ToolError)?.code ?? 'unexpected'), retryable: false });
      }
    },
  );

  return server;
}

serveStdio(createServer);
