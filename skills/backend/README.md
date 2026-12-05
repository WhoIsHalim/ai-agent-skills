# Backend skill card

Server-side design decisions: the contract you commit to, the data model behind it, the failure behaviour when a dependency dies, and the numbers that tell you the design is wrong.

## When to use

- Designing or changing an HTTP, gRPC or event contract.
- Choosing a schema, an index, a partition key or a migration sequence.
- Sessions, tokens, authorization boundaries.
- Caching, background jobs, retries, idempotency, rate limits.
- Building a tool server or integration an AI agent calls.

## When not to use

- Pipelines, containers, Kubernetes, on-call and cloud spend: `devops`.
- Screens and interaction: `web-design` or `mobile`.
- Reviewing a diff someone else wrote: `code-review`.
- Test strategy and flake triage: `testing-qa`.

## Inputs you need

Expected requests per second and peak multiplier, row counts now and in two years, the consistency the product actually needs, the SLO, the language and database already in use, and who calls the endpoint.

## Outputs to expect

A contract with its evolution rules, a schema plus index plan justified by query patterns, a migration sequence that the previous binary survives, a failure behaviour per dependency, and a short list of metrics and alerts.

## Files in this skill

| File | Use it for |
|---|---|
| `references/api-design.md` | Contract style, versioning, errors, pagination, idempotency |
| `references/database-at-scale.md` | Indexing, partitioning, migrations, connection pooling |
| `references/auth-and-sessions.md` | Password hashing, session and token design, authorization |
| `references/reliability-observability-deploy.md` | Timeouts, retries, circuit breakers, SLOs, alerts |
| `references/production-hardening.md` | The pre-launch checklist that catches the boring outages |
| `references/building-mcp-and-integrations.md` | Tool servers and third-party integrations |

## Limits

Capacity numbers here are order-of-magnitude starting points, not benchmarks. Nothing replaces a load test on production-shaped data. Vendor limits and prices change; the numbers in the references carry a date in `CLAIMS.md`.

## Right and wrong

**Wrong:** "Add an index on every foreign key to speed up joins."
**Why:** unused indexes cost write throughput and disk, and the slow query usually filters on a column nobody indexed.
**Right:** "Index the columns the hot query filters and sorts on, in that order, then confirm with `EXPLAIN (ANALYZE, BUFFERS)` on production-shaped data that the plan uses it."

**Wrong:** "Retry the payment call three times."
**Why:** without an idempotency key, that charges three times.
**Right:** "Send an idempotency key, retry only on timeout and 5xx with exponential backoff and jitter, cap at three attempts, and reconcile in the webhook handler."

## Verification

- `EXPLAIN (ANALYZE, BUFFERS)` on every query you added or indexed.
- Contract tests against the published schema in CI.
- A failure drill: stop the database, the cache and one dependency, and confirm the endpoints fail the way you documented.
- Load test at peak times two with a p99 target, not an average.
