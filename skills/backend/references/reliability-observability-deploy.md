# Reliability, observability, and deployment

Numbers here are defaults to start from, not laws. Every one of them is a parameter you tune against a measured baseline; the rule is that the number exists and someone owns it.

## Contents

1. Timeouts, retries and budgets
2. Failure isolation
3. SLOs and error budgets
4. Signals, logs and traces
5. Alerts that survive a year
6. Health checks and shutdown
7. Configuration and secrets
8. Deployment
9. Capacity and cost
10. Incident habits
Sources

## 1. Timeouts, retries and budgets

**Timeout hierarchy.** Every call has a timeout, and the caller's is shorter than the callee's. A request with a 3-second budget does not contain a 5-second database call. Write the budget down per hop:

| Hop | Default | Note |
|---|---|---|
| Edge / load balancer | 30 s | The outer wall; nothing behind it should be slower |
| Application request budget | 10 s | What the user waits before they see an error |
| Internal service call | 2 s | Must be shorter than what remains of the request budget |
| Database statement | 1-3 s | Set `statement_timeout`; a runaway query is an outage |
| Third-party API | 5 s connect + read | With one retry only if the call is idempotent |

**Retry arithmetic.** Retries multiply load exactly when the system is failing. With three attempts and no budget, a dependency at 100% failure sees three times the traffic. Budget it:

- Retry only idempotent operations, and carry an idempotency key so the retry is safe.
- Cap attempts (2-3), use exponential backoff with full jitter, and cap total retry time inside the request budget.
- Give retries their own token bucket so a retry storm cannot exceed, say, 10% of normal traffic.
- Never retry on a timeout without checking the outcome first when the operation is not idempotent: a timeout is an unknown result, not a failure.

**Circuit breaker.** Open after a failure ratio over a minimum sample (for example 50% of 20 requests in 10 seconds), stay open for a short window, then half-open with a single probe. Log the transition; a breaker that flaps silently is worse than none.

## 2. Failure isolation

| Pattern | Use | Cost |
|---|---|---|
| Bulkhead | Separate pools or concurrency limits per dependency | Capacity is stranded when one pool is idle |
| Queue with a cap | Absorb bursts | A cap that is too high converts an outage into a long tail of stale work |
| Load shedding | Reject early with 429 or 503 when saturated | You choose who gets rejected, which is a product decision |
| Outbox | Publish events in the same transaction as the write | A relay process to run and monitor |
| Idempotent consumer | Every queue consumer | Requires a dedupe store with retention |

The failure mode to design against is a slow dependency, not a dead one. A dead dependency fails fast and the breaker opens; a slow one holds every thread until the pool is exhausted. Concurrency limits and statement timeouts are what keep a slow dependency from taking the whole service.

## 3. SLOs and error budgets

An SLO is a target for a user-visible signal, with a window: "99.9% of `POST /orders` succeed in under 800 ms over 28 days". The error budget is the complement: 0.1% of 28 days is about 40 minutes.

| Budget state | Policy |
|---|---|
| Above 50% remaining | Ship normally |
| Below 50% | Only changes with a rollback plan and an owner |
| Below 10% | Feature work stops; reliability work takes priority until the budget recovers |
| Exhausted | Freeze releases except fixes, and review what consumed it |

Write the policy down before you need it, because the argument about whether to freeze is unwinnable during an incident. Choose the SLI from what users experience (success rate, latency percentile), not from CPU.

## 4. Signals, logs and traces

- **Metrics:** the four golden signals per service: latency (p50, p95, p99, never the mean), traffic, errors (by class), saturation (queue depth, pool usage, CPU throttling). Percentiles over a fixed window; averages hide the tail users feel.
- **Logs:** structured JSON, one line per event, with a request id, the route, the status, the duration, and the user or tenant id. No secrets, no tokens, no full request bodies by default. Sample verbose levels; keep errors complete.
- **Traces:** propagate W3C Trace Context, sample at the edge (1-10% is usually enough) and always sample errors and slow requests. A trace that exists only on the happy path is decoration.
- **Cardinality:** never put a user id or a raw URL into a metric label. That is how a metrics bill becomes an incident of its own.

## 5. Alerts that survive a year

Two kinds only: symptoms users feel, and imminent capacity limits. Everything else is a dashboard.

```yaml
# Symptom: the SLO is burning fast. Page.
- alert: OrdersErrorBudgetFastBurn
  expr: |
    (sum(rate(http_requests_total{route="/orders",code=~"5.."}[5m]))
     / sum(rate(http_requests_total{route="/orders"}[5m]))) > 0.02
  for: 5m
  labels: { severity: page }
  annotations:
    summary: "Order errors above 2% for 5 minutes"
    runbook: "https://runbooks.example.com/orders-errors"

# Capacity: the pool will be exhausted before anyone can react. Page.
- alert: DatabasePoolSaturation
  expr: avg_over_time(db_pool_in_use_ratio[10m]) > 0.9
  for: 10m
  labels: { severity: page }
```

Every alert carries a runbook link and a reason for its threshold. Delete any alert that has not fired with a real cause in six months, or fix its threshold; noise trains people to ignore pages, which is how a real page gets missed.

## 6. Health checks and shutdown

- **Liveness** answers "is this process able to make progress". Failing it restarts the process, so it must not depend on the database, or a database blip restarts your whole fleet.
- **Readiness** answers "should traffic come here now". It may check dependencies, and failing it removes the instance from the load balancer without a restart.
- **Graceful shutdown:** stop accepting new requests, let in-flight requests finish inside the request budget, close pools, exit. Handle `SIGTERM`, and set the termination grace period longer than your slowest request.

## 7. Configuration and secrets

- Config from the environment, one build for every environment, no environment-specific code paths.
- Secrets in a secret manager, fetched at runtime, rotated on a schedule, never in the image, the repo, or a build log. Rotating must not require a redeploy: read the current version, cache briefly, refresh.
- Feature flags for risky changes, each with an owner and an expiry date. A flag with no expiry is permanent branching logic nobody remembers.
- Version every config change and make it reviewable. A config change is a deploy.

## 8. Deployment

- Build once, promote the same artifact. Rebuilding between stages invalidates the tests you ran.
- Roll out gradually with an automatic rollback on an error-rate or latency regression, and say who is on the hook if it does not fire.
- Migrations ship separately, backward compatible with the running binary: expand, migrate, contract. The details live in `database-at-scale.md`.
- Containers: non-root, minimal base, read-only filesystem where possible, resource requests and limits set from measurement.
- Record the version in the running process and expose it; "what is deployed" must be answerable in one request.

## 9. Capacity and cost

- Load test realistic traffic (mix, payload size, concurrency), not a single endpoint in a loop.
- Find the first bottleneck before launch; it is usually the database, and it is usually a missing index or a pool that is too small.
- Set autoscaling on the signal that saturates first (queue depth or concurrency), not on CPU alone.
- Cost per environment and per request visible, with an owner. A cost dashboard nobody reads is a surprise invoice.

## 10. Incident habits

- Severity levels with examples, and who declares each.
- One incident commander, one communications owner, one scribe. The commander does not debug.
- A status page update within the first 15 minutes, even if it says "investigating".
- Blameless review within a week: timeline, contributing causes, what made it worse, and actions with owners and dates.
- Track the actions. An incident without a closed action is a rehearsal for the next one.

## Sources

- The patterns here are standard practice; the thresholds are defaults to tune. No single source was re-read for this pass, so treat specific numbers as starting points rather than citations.
