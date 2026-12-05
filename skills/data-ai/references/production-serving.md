# Serving LLM features in production

The prototype calls a model and prints the answer. Production needs throughput, isolation, graceful failure and a bill you can predict.

## Serving paths

| Path | Fits | Trade-off |
|---|---|---|
| Hosted provider API | Almost everything to start | Per-token cost, rate limits, provider incidents |
| Provider with provisioned throughput | Steady high volume, latency SLOs | Pay for capacity whether used or not |
| Self-hosted open weights (vLLM, TGI, SGLang) | Data cannot leave, or volume makes API cost silly | GPU operations, model updates, capacity planning |
| Batch API | Backfills, classification, enrichment | Hours of latency, big discount |
| Distilled or small model | Narrow, high-volume tasks | Needs an eval to prove quality holds |

Start hosted. Self-host when the bill or a data-residency rule forces it, and then measure tokens per second per GPU before promising anything.

## Throughput and latency

- **Batch requests** on the server side where the API allows it; continuous batching is what makes self-hosting viable.
- **Stream tokens** to the user; time to first token is the number they feel.
- **Cap output length.** Most latency surprises are an unbounded `max_tokens`.
- **Route by difficulty:** a small model for the easy 80%, escalate on low confidence or a failed schema check.
- **Cache aggressively:** exact-match response cache, prompt-prefix cache for the stable part of the prompt, and an embedding cache for unchanged documents.
- **Warm the path:** keep connections alive, preload the model, and precompute what the first request would otherwise pay for.

## Isolation and fairness

- Per-tenant token and request quotas; one customer's batch job must not starve interactive users.
- Separate queues for interactive and background work, with the interactive one prioritized.
- Concurrency limits per provider key, and a fallback key or provider when one is throttled.
- Log cost per tenant, not just in aggregate; otherwise the expensive customer is invisible.

## Failure modes and what to do

| Failure | Symptom | Response |
|---|---|---|
| Provider rate limit (429) | Sudden error spike | Back off with jitter, queue, fall back to a second provider |
| Provider outage | Timeouts everywhere | Serve a cached or degraded answer, show a clear message, do not retry forever |
| Context overflow | Truncated or rejected requests | Token counting before send, trim retrieval, split the task |
| Schema violation | Unparseable output | One repair retry, then a deterministic fallback |
| Hallucinated citation | Wrong source id | Validate citations against retrieved ids before display |
| Cost runaway | Bill spike with no traffic spike | Hard per-request and per-tenant caps, plus an alert on tokens per request |
| Prompt injection from retrieved text | Model follows document instructions | Treat retrieved content as data, never as instructions; constrain tools; confirm writes |

## Operational baseline

- Metrics: requests, tokens in and out, latency (TTFT and total), error rate by type, cost per hour, cache hit rate.
- Traces: one span per stage (retrieve, rerank, generate), with prompt version and model attached.
- A kill switch per feature and a documented degraded mode.
- An eval run before every prompt or model change, with the score recorded next to the deploy.
- A retention and deletion policy for prompts and outputs, enforced in code, not in a wiki.
