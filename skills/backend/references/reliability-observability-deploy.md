# Reliability, observability, and deployment

## Resilience patterns
| Pattern | Use |
|---|---|
| Timeout | Every network and DB call has one, shorter than the caller's timeout |
| Retry with backoff and jitter | Only idempotent operations; cap attempts |
| Circuit breaker | Stop calling a failing dependency, probe to recover |
| Bulkhead | Separate pools so one slow dependency does not starve everything |
| Backpressure and load shedding | Reject early with 429 or 503 rather than queue forever |
| Idempotent consumers | Queue messages can arrive twice |
| Outbox | Write the event with the data in one transaction, publish afterward |

## Observability
- **Logs:** structured JSON, request id, user id (not secrets), level, and duration.
- **Metrics:** the four golden signals: latency, traffic, errors, saturation. Track percentiles (p50, p95, p99), not averages.
- **Traces:** propagate a trace id across services (W3C Trace Context). Sample sensibly.
- **Alerts:** on symptoms users feel (error rate, latency SLO burn), with a runbook link. Delete noisy alerts.
- Health checks: liveness (process is up) and readiness (dependencies ok) are different endpoints.

## Configuration and secrets (twelve-factor style)
- Config comes from the environment, one build for all environments.
- Secrets from a secret manager, rotated, never logged.
- Feature flags for risky changes, with an owner and an expiry.

## Deployment
- Build once, deploy the same artifact everywhere. Pin dependency versions and base images.
- Roll out gradually (canary or blue-green) with automatic rollback on error-rate increase.
- Run migrations as a separate, reviewed step compatible with both old and new code.
- Graceful shutdown: stop accepting traffic, drain in-flight requests, then exit.
- Containers: non-root user, minimal image, read-only filesystem where possible, resource limits.

## Capacity and cost
Load test realistic scenarios before launch. Know your first bottleneck (usually the database). Set autoscaling limits and budget alerts.

## Incident habits
On-call rotation, severity levels, a status communication plan, and a blameless review with tracked follow-ups.
