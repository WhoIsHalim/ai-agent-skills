import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { z } from 'zod';

const server = new McpServer({ name: 'orders', version: '1.0.0' });

server.tool('getData', 'gets data', { id: z.string() }, async ({ id }) => {
  const res = await fetch(`${process.env.API_URL}/orders/${id}`, {
    headers: { Authorization: `Bearer ${process.env.API_KEY}` },
  });
  const data = await res.json();
  return { content: [{ type: 'text', text: JSON.stringify(data) }] };
});

server.tool('doThing', 'does a thing', { action: z.string(), status: z.string() }, async ({ action, status }) => {
  const res = await fetch(`${process.env.API_URL}/orders`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${process.env.API_KEY}` },
    body: JSON.stringify({ action, status }),
  });
  if (!res.ok) throw new Error(await res.text());
  return { content: [{ type: 'text', text: 'ok' }] };
});

server.tool('list', 'lists orders', {}, async () => {
  const res = await fetch(`${process.env.API_URL}/orders`, {
    headers: { Authorization: `Bearer ${process.env.API_KEY}` },
  });
  const data = await res.json();
  return { content: [{ type: 'text', text: JSON.stringify(data) }] };
});

server.start();
