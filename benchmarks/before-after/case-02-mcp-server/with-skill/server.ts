import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { z } from 'zod';

const MAX_LIMIT = 50;
const MAX_TEXT = 4000;

type ToolError = { code: string; message: string; retryable: boolean };

const fail = (e: ToolError) => ({
  content: [{ type: 'text' as const, text: JSON.stringify({ error: e }) }],
  isError: true,
});

// Auth is checked per call against the caller's token, never trusted from tool arguments.
async function requireAuth(extra: { authInfo?: { token?: string } }): Promise<string> {
  const token = extra?.authInfo?.token;
  if (!token) throw { code: 'unauthenticated', message: 'missing token', retryable: false } satisfies ToolError;
  return token;
}

function truncate(text: string, max = MAX_TEXT) {
  return text.length > max ? `${text.slice(0, max)}... (truncated)` : text;
}

const server = new McpServer({ name: 'orders', version: '1.0.0' });

server.tool(
  'search_orders',
  'Find orders by customer, status and date range. Use this before get_order when you do not already know an order id. Returns one page of orders plus next_cursor.',
  {
    customer: z.string().min(1).describe('Customer id or exact email address.'),
    status: z.enum(['pending', 'paid', 'refunded', 'cancelled']).optional().describe('Only orders in this state.'),
    limit: z.number().int().min(1).max(MAX_LIMIT).default(20).describe('Page size, at most 50.'),
    cursor: z.string().optional().describe('next_cursor from a previous page.'),
  },
  { readOnlyHint: true, idempotentHint: true },
  async (args, extra) => {
    try {
      const token = await requireAuth(extra);
      const limit = Math.min(args.limit ?? 20, MAX_LIMIT);
      const qs = new URLSearchParams({ customer: args.customer, limit: String(limit) });
      if (args.status) qs.set('status', args.status);
      if (args.cursor) qs.set('cursor', args.cursor);
      const res = await fetch(`${process.env.API_URL}/orders?${qs}`, {
        headers: { Authorization: `Bearer ${token}` },
        signal: AbortSignal.timeout(10_000),
      });
      if (!res.ok) return fail({ code: `upstream_${res.status}`, message: 'orders search failed', retryable: res.status >= 500 });
      const body = await res.json();
      const text = JSON.stringify({ orders: body.data, next_cursor: body.next_cursor ?? null });
      return { content: [{ type: 'text' as const, text: truncate(text) }] };
    } catch (e) {
      return fail({ code: 'search_failed', message: String((e as ToolError)?.code ?? 'unexpected'), retryable: true });
    }
  },
);

server.tool(
  'get_order',
  'Read one order by id, with its line items and current status. Use after search_orders or when the user gives an order id.',
  { id: z.string().min(1).describe('Order id, as returned by search_orders.') },
  { readOnlyHint: true },
  async ({ id }, extra) => {
    try {
      const token = await requireAuth(extra);
      const res = await fetch(`${process.env.API_URL}/orders/${encodeURIComponent(id)}`, {
        headers: { Authorization: `Bearer ${token}` },
        signal: AbortSignal.timeout(10_000),
      });
      if (res.status === 404) return fail({ code: 'not_found', message: `no order ${id}`, retryable: false });
      if (!res.ok) return fail({ code: `upstream_${res.status}`, message: 'order read failed', retryable: res.status >= 500 });
      return { content: [{ type: 'text' as const, text: truncate(JSON.stringify(await res.json())) }] };
    } catch (e) {
      return fail({ code: 'read_failed', message: String((e as ToolError)?.code ?? 'unexpected'), retryable: true });
    }
  },
);

server.tool(
  'create_invoice',
  'Create an invoice for an existing order. This writes money-bearing records: call it only when the user asked for an invoice in this conversation.',
  {
    order_id: z.string().min(1).describe('Order to invoice.'),
    due_days: z.number().int().min(0).max(120).default(14).describe('Days until the invoice is due.'),
  },
  { destructiveHint: false, idempotentHint: true },
  async ({ order_id, due_days }, extra) => {
    try {
      const token = await requireAuth(extra);
      const res = await fetch(`${process.env.API_URL}/orders/${encodeURIComponent(order_id)}/invoices`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json', 'Idempotency-Key': order_id },
        body: JSON.stringify({ due_days }),
        signal: AbortSignal.timeout(15_000),
      });
      if (!res.ok) return fail({ code: `upstream_${res.status}`, message: 'invoice creation failed', retryable: res.status >= 500 });
      return { content: [{ type: 'text' as const, text: truncate(JSON.stringify(await res.json())) }] };
    } catch (e) {
      return fail({ code: 'invoice_failed', message: String((e as ToolError)?.code ?? 'unexpected'), retryable: false });
    }
  },
);

server.start();
