---
name: code-review
description: Review code changes for correctness, security, maintainability, and tests, and write feedback that is specific and actionable. Use when asked to review a diff, pull request, or file, or to self-review before opening a PR.
---

# Code review

The goal is to find real problems and help the author ship. Review the change, not the person.

## 1. Understand the intent

Read the description, linked issue, and tests first. State the goal in one sentence. If you cannot, ask before reviewing details.

## 2. Review in passes

1. **Design:** does the change fit the architecture? Is it in the right place? Is there a simpler approach?
2. **Correctness:** trace the main path and the edge cases: empty input, null, large input, concurrency, time zones, partial failure, retries.
3. **Security:** see `references/review-checklist.md`. Untrusted input, authorization, secrets, injection, unsafe deserialization.
4. **Tests:** do they fail without the change? Do they cover failure paths? Are they deterministic?
5. **Readability:** names, function size, comments that explain why, dead code.
6. **Operations:** logging, metrics, migrations, config, backward compatibility, rollout and rollback.

## 3. Write useful comments

- Say what is wrong, why it matters, and a concrete fix or question.
- Label severity: **blocker** (must fix), **suggestion** (should consider), **nit** (optional style), **question**.
- Give evidence: the line, the input that breaks it, the failing scenario.
- Prefer questions over commands when unsure ("What happens if this list is empty?").
- Praise good decisions briefly and specifically.

Example:
> **blocker** `orders.py:88`: `discount` is read from the request body and applied without checking the user's tier, so any caller can set 100%. Compute it server-side from the account record.

## 4. Scope discipline

Review what changed. Raise unrelated problems separately. Ask for a split if the change mixes refactoring with behavior.

## 5. Verdict

End with a summary: what the change does, the blockers, the overall call (approve, approve with suggestions, request changes). If you did not run the code or tests, say so.

## 6. As an author

Self-review the diff before asking others. Keep changes small. Explain the why in the description. Respond to every comment, and thank reviewers for catches.
