# Reviewing at expert level

## 1. The standard (from Google's public engineering practices)
Approve a change once it definitely improves the overall health of the code, even if it is not perfect. There is no perfect code, only better code. Block only for changes that worsen code health, add unwanted features, or carry real risk. Technical facts and data outrank opinions. On style, the style guide decides, and what it does not cover is personal preference. Design is judged on principles, not taste. Prefix minor polish with "Nit:".

## 2. What to look for, in priority order
1. **Design:** right place, right abstraction, fits the system, does not pre-build for imagined needs.
2. **Functionality:** does it do what the author intended, and is that good for users? Think about edge cases, concurrency, and failure.
3. **Complexity:** could another engineer understand it quickly and change it safely? Over-engineering counts as a defect.
4. **Tests:** present, meaningful, would fail when the code breaks.
5. **Naming, comments, documentation:** names say what, comments say why, docs updated.
6. **Consistency and style:** follow existing patterns.
7. **Every line:** read every human-written line. Skim generated or data files, but know what they are.
8. **Context:** view the change in the file and the system, not only the diff.

## 3. Risk-based depth
| Change type | Review focus |
|---|---|
| Auth, payments, permissions | Authorization paths, input validation, logging, rollback, second reviewer |
| Database migration | Locks, backfill size, compatibility with old code, rollback, index builds |
| Concurrency or caching | Races, ordering, invalidation, idempotency |
| Public API | Compatibility, naming, errors, docs, versioning |
| Dependency update | Changelog, license, transitive changes, lockfile diff |
| Config or infrastructure | Blast radius, environment differences, secrets |
| Refactor | Behavior unchanged, tests unchanged, small steps |
| UI | Screenshots at several sizes, keyboard and screen reader behavior |

## 4. Reviewing large or messy changes
- Ask to split: refactor separate from behavior, mechanical moves separate from logic.
- Review in layers: tests first (they state the intent), then interfaces, then implementation.
- Use the tool's "ignore whitespace" and move detection.
- If you cannot review it well, say so and request a walkthrough or a pairing session. Do not rubber-stamp.

## 5. Reviewing AI-generated code
- Treat it as a draft from a fast junior: read every line.
- Check that APIs and package names exist (hallucinated imports), versions match the project, and error handling is real.
- Look for duplicated logic the code base already has, silent exception swallowing, over-broad try/except, test code that asserts nothing, and tests that pass by mocking the thing under test.
- Verify security-sensitive spots (input validation, authorization, secrets) by hand.
- Run it. Do not review only by reading.

## 6. Writing comments (from Google's guidance on comments)
- Comment on the code, never the person. Explain why. Balance direction with letting the author choose.
- Ask for simplification or a clarifying comment in the code, instead of explaining complexity in the thread.
- Good: "This adds threading with no measurable benefit I can see, which makes it harder to reason about. Single-threaded would be simpler." Bad: "Why on earth did you use threads?"
- Offer a concrete alternative when the fix is not obvious. Do not rewrite the change for them.
- Use severity labels (blocker, suggestion, nit, question, praise).
- Handle disagreement with data, then a short call, then a tech lead or owner decides. Do not stall for days.

## 7. Speed and flow
- Respond quickly: reviews should not be the bottleneck (aim for the same business day).
- Prefer one thorough pass over many trickled comments.
- Approve with minor comments when the author can fix them without another round.

## 8. As the author
Keep changes small and single-purpose. Write a description with what, why, risk, and how you tested. Self-review first. Add screenshots or output. Mark generated code and where you used AI help. Respond to every comment with a fix or a reason.

## 9. Review automation
Linters and formatters (so humans skip style), type checks, tests and coverage deltas, security scanners, dependency review, preview deployments, danger-style rules (PR size, missing tests, changelog). Automate what a tool can decide so reviewers spend time on design and risk.
