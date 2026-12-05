# LLM evaluation, cost and latency

If you cannot measure the change, you cannot ship it. Evaluation is the engineering discipline that turns "feels better" into a number you can regress.

## Build the eval set first

- **50-200 real examples** from actual usage or realistic simulation. Small and honest beats large and synthetic.
- **Cover the failure classes:** ambiguous input, missing context, out-of-scope requests, adversarial input, non-English, very long input, and the format edge cases.
- **Record the expected outcome**, not the expected wording: the facts that must appear, the fields that must match, the refusal that must happen.
- **Split** into a development set you iterate on and a held-out set you touch rarely, or you will tune to the test.

## Scoring methods, weakest to strongest

| Method | Good for | Watch out |
|---|---|---|
| Exact match / schema validity | Structured output, classification | Brittle for free text |
| Contains required facts | Grounded answers | Misses contradictions and extra claims |
| Similarity to a reference | Rough regression signal | Rewards paraphrase, ignores truth |
| LLM as judge with a rubric | Subjective quality at scale | Bias toward long answers, position bias, judge drift; pin the judge model and version |
| Human review on a sample | Calibrating everything else | Slow and expensive; use it to validate the judge |
| Task success (did the user finish?) | The only metric that pays | Needs product instrumentation |

Best practice: a deterministic check where possible, an LLM judge with a written rubric where not, and a human sample to keep the judge honest.

## Regression gates

- Run the eval on every prompt, model or retrieval change, in CI.
- Fail the build on a drop beyond a threshold you chose in advance (for example, more than 2 points on the pass rate, or any regression in a critical class).
- Track scores over time with the prompt version attached, so a slow drift is visible.
- Keep a few "golden" cases that must never fail; they catch catastrophic changes fastest.

## Cost model

Cost per 1000 requests is roughly (input tokens x input price + output tokens x output price) x 1000, plus retrieval, embedding and infrastructure. Write it down before launch, then verify against the invoice.

Levers, roughly in order of payoff:

1. **Shorter prompts.** Retrieved context is usually the biggest cost and the easiest to trim.
2. **Smaller model for the easy majority.** Route by difficulty or by task type; keep the big model for the hard tail.
3. **Caching.** Exact-match cache for identical requests; provider-side prompt caching for a stable prefix (put the static system prompt and documents first).
4. **Streaming.** Does not cut cost, but cuts perceived latency dramatically.
5. **Batching.** For offline work (classification, summarisation backfills), batch APIs are much cheaper than synchronous calls.
6. **Output limits.** Cap max tokens; most overruns are a missing stop condition.

## Latency budget

Break the budget per stage: retrieval, rerank, time to first token, generation. A 30-second answer is unusable even if correct.

- Stream the first token; show progress.
- Set a hard timeout and a fallback answer.
- Precompute what can be precomputed (embeddings, summaries, common answers).
- Measure p95, not the average; the tail is what users complain about.

## Production guardrails

- Validate output against a schema before it reaches the UI or a database.
- Cap retries (one), and log why the retry happened.
- Keep a kill switch per feature, and a degraded mode that still works without the model.
- Log prompt version, model, tokens, latency and outcome for every call, with a retention and deletion policy that matches your privacy commitments.
