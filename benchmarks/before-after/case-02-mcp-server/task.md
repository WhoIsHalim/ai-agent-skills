# Task: an MCP server over an orders API

Expose an existing orders API to an AI agent as a Model Context Protocol server: find orders, read
one order, and create an invoice for an order. The upstream API needs a bearer token, paginates with
a cursor, and returns errors as JSON with a `code` field.

`baseline/` is the draft from the common defaults: wrap the endpoints, one tool per endpoint.
`with-skill/` is the same server built under `skills/backend/references/building-mcp-and-integrations.md`.
`checks.py` encodes the rules that reference states.
