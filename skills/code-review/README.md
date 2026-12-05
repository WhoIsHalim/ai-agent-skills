# Code review skill card

Review as a risk-sorting exercise: find what can hurt in production or in six months, say it once, and keep the author moving.

## When to use

- Reviewing a pull request or a diff, including AI-generated changes.
- Preparing your own change so it is cheap to review.
- Setting review rules for a team: size limits, what blocks, what waits.

## When not to use

- Writing the feature itself: `backend`, `web-design`, `mobile`.
- A security audit of a system: `cybersecurity`.
- Designing the test suite: `testing-qa`.

## Inputs you need

The diff, the requirement it serves, the parts of the system it touches, whether it is reversible, and the test evidence. Without the requirement you can only review style.

## Outputs to expect

Comments ordered by risk, each naming the failure it prevents; an explicit approve or block; and the one or two things worth fixing now rather than a list of everything.

## Files in this skill

| File | Use it for |
|---|---|
| `references/review-checklist.md` | The ordered pass: correctness, security, data, performance, tests, readability |
| `references/reviewing-at-expert-level.md` | Large diffs, AI-written code, review comments that land, automation |

## Limits

Review cannot verify runtime behaviour. If the change touches money, auth or a schema, demand evidence: a test, a rehearsal, or a screenshot. Nothing here substitutes for running the code.

## Right and wrong

**Wrong:** "Consider adding error handling here."
**Why:** it names no failure, so the author cannot tell whether you found a bug or are decorating.
**Right:** "If `fetch` rejects, `data` stays undefined and line 42 renders a blank dashboard with no retry. Catch it and show the retry state."

**Wrong:** reviewing a 900-line PR line by line and approving it.
**Why:** the risk is concentrated in the migration and the auth change, and line-by-line reading hides that.
**Right:** "Split this: migration and authz first, the UI refactor after. I reviewed the first two paths; the rest is mechanical."

## Verification

- `python3 examples/code-review/review-lint.py <diff>` for the mechanical checks this skill automates.
- For each blocking comment, one sentence on the failure it prevents.
- After approval, confirm the tests that cover the changed path actually ran.
