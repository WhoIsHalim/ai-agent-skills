# Testing and QA skill card

Fast, trustworthy feedback that catches the bugs this system actually has.

## When to use

- Planning tests by layer, adding coverage where defects happen.
- Playwright and end-to-end design, API and contract tests.
- Migration and database tests, performance tests.
- Flaky test triage, mutation testing, release gates.

## When not to use

- Fixing the defect itself.
- Threat modelling: `cybersecurity`.
- Capacity planning of infrastructure: `devops`.

## Inputs you need

Where defects have actually occurred, the critical user paths, the test runtime budget, the environments available, and what blocks a release today.

## Outputs to expect

A test plan by layer with the risk each test covers, the end-to-end paths worth their runtime, fixtures and data strategy, a flake policy, and release gates with owners.

## Files in this skill

| File | Use it for |
|---|---|
| `references/test-architecture-and-web-testing.md` | Layers, Playwright patterns, API and contract tests |
| `references/edge-case-catalog.md` | The boundary cases people forget, by input type |
| `references/test-plan-template.md` | A plan you can fill in and hand over |

## Limits

Coverage percentage is not a quality measure. End-to-end tests cannot prove correctness of every path; they prove the critical ones still work. Performance tests need production-shaped data and hardware.

## Right and wrong

**Wrong:** "We need 90% coverage."
**Why:** it rewards testing getters and ignores the money path.
**Right:** "Every route that moves money or permissions has a test that fails if authorization breaks; the rest is judged by defect history."

**Wrong:** `await page.waitForTimeout(2000)` in every test.
**Why:** slow, and it fails on a slow day and passes on a broken one.
**Right:** wait on the state you need: `expect(locator).toBeVisible()`, or a network response for the call that matters.

## Verification

- Run the suite three times: a flake shows up as a difference.
- Break the code on purpose (mutation) and confirm a test fails.
- Time the suite; the fast layer should stay under a couple of minutes.
