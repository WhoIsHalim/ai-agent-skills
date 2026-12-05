# Backend at scale: no errors, no slowness, no holes

The three failures are separate problems with separate tools. Errors come from unhandled partial failure. Slowness comes from queues, locks and missing indexes. Holes come from trusting input and skipping authorization. Work them in that order.

## 1. Capacity, before architecture

- **Measure the unit cost first:** p50 and p95 latency per endpoint, queries per request, bytes per request. Everything after this is arithmetic.
- **Little's law:** concurrency = arrival rate x latency. 500 rps at 200 ms needs 100 concurrent workers, not 500.
- **Know your saturation point** and what breaks first: CPU, connections, lock waits, queue depth, or a downstream dependency.
- **Backpressure beats queues.** A bounded queue that rejects is a feature. An unbounded queue converts a slow dependency into an outage.
- **Load shed deliberately:** when saturated, return 429/503 fast for low-priority traffic rather than degrading everyone.

## 2. The request path

| Concern | Do | Avoid |
|---|---|---|
| Timeouts | Every outbound call gets a deadline, shorter than the caller's | Default infinite timeouts on HTTP clients |
| Retries | Only idempotent operations, exponential backoff with jitter, capped (2-3) | Retrying inside a retry, retrying 4xx |
| Circuit breaker | Open on sustained failure, fail fast, half-open probe | Hammering a dead dependency |
| Bulkheads | Separate pools per dependency | One shared pool where one slow dependency starves the rest |
| Concurrency limits | Cap in-flight work per dependency and per tenant | Unlimited fan-out |
| Deadlines | Propagate the remaining budget downstream | Each hop starting a fresh 30 s clock |

A request that has already timed out should not keep working. Cancel the work, or you pay for it twice.

## 3. Data layer under load

**Connections.** Postgres connections are expensive; app-side pools are per process, so 20 workers x 20 connections is 400. Put a pooler in front: PgBouncer, PgCat (Rust, adds sharding and load balancing) or PgDog. Transaction pooling multiplexes best but breaks session state (advisory locks, `SET`, some prepared statement setups), so check the pooler's supported features before switching modes.

**Queries.** Every list endpoint needs an index that matches its filter and sort order. Keyset pagination instead of OFFSET. `EXPLAIN (ANALYZE, BUFFERS)` on the slowest ten queries, monthly. Watch for N+1 in ORMs: eager loading is cheaper than a hundred round trips.

**Locks.** Take locks in a consistent order; keep transactions short; never hold a lock across a network call. Expect deadlocks at scale and retry them at the transaction boundary.

**Write volume.** Batch inserts, use `COPY` for bulk loads, avoid updating rows that did not change, and keep hot rows (counters, balances) out of wide tables. Consider append-only event rows plus a derived aggregate when a counter becomes a bottleneck.

**Replicas.** Read replicas scale reads and introduce lag. Anything that reads its own write must go to the primary, or the UI will show stale data after a save.

**Caching.** Cache-aside with a TTL and a stampede guard (single-flight or a short lock). Version keys so a schema change invalidates cleanly. Never cache authorization decisions without an invalidation path.

**Partitioning and archiving.** Range-partition by time for append-heavy tables and drop old partitions instead of deleting rows. Archive cold data rather than carrying it in the hot path.

## 4. Background work

| Need | Options | Note |
|---|---|---|
| Simple deferred jobs | RQ, arq, Huey | Redis-backed, small surface |
| Higher throughput, retries, priorities | Celery, Dramatiq, Taskiq | Celery is the default with the most ecosystem and the most sharp edges; Dramatiq and Taskiq are lighter and more predictable |
| Durable multi-step workflows | Temporal, Restate, or a state machine in your own DB | Use when a job is a process, not a task |
| Scheduled work | A scheduler plus a lock so two instances do not both run it | Every scheduler needs single-flight |

Rules: consumers must be idempotent (at-least-once is the norm), every queue needs a dead-letter queue with an alert, visibility timeouts must exceed the longest job, and a poison message must be quarantined rather than retried forever.

## 5. Multi-tenancy

- Enforce tenant scope in the query (`WHERE tenant_id = $1`), not in application code that can be forgotten.
- Per-tenant rate limits and quotas, so one customer cannot consume the platform.
- Per-tenant connection and concurrency caps for expensive operations.
- Test isolation: a test that queries as tenant A must never return tenant B's row.

## 6. Security that holds at scale

- **Authorize every object access** at the query level; the top API risk is broken object-level authorization.
- **Validate input at the boundary** with a schema, and re-validate anything crossing a trust boundary again.
- **Secrets** from a manager, rotated, never in the image or the repo; short-lived credentials over static keys.
- **Dependencies and images** scanned in CI (Semgrep or CodeQL for code, pip-audit or Dependabot for packages, Trivy or Grype for images), with an SBOM and a policy for what blocks a merge.
- **Rate limit and lock out** on authentication endpoints; log authentication failures without logging credentials.
- **Audit log** for privileged actions, append-only, with retention that matches your policy.

## 7. Prove it before users do

- **Load test the shape of real traffic**, not a single endpoint: k6, Vegeta or Locust, run against a production-like dataset.
- **Test the tail:** p99 latency and error rate at 2x expected peak.
- **Soak test** for hours to find leaks, connection drift and disk growth.
- **Spike test** to see whether autoscaling and backpressure actually engage.
- **Chaos, small and scheduled:** kill a pod, add 300 ms of latency to a dependency, expire a credential. If the runbook has never run, it is a guess.

## Checklist before calling a service production-ready

- Every dependency has a timeout, a retry policy and a circuit breaker.
- The pooler is in front of Postgres and its mode is documented.
- The slowest ten queries have been explained and indexed.
- Every queue has a DLQ, an alert and an idempotent consumer.
- Per-tenant limits exist for the expensive paths.
- Load, soak and spike tests have run against production-sized data.
- Scans run in CI and something actually blocks on them.
- A rollback and a runbook exist, and both have been executed at least once.
