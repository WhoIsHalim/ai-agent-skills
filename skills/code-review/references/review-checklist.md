# Review checklist

## Correctness
- [ ] Handles empty, null, minimum, maximum, and duplicate inputs
- [ ] Off-by-one and boundary conditions checked
- [ ] Errors are handled or deliberately propagated, never swallowed silently
- [ ] Concurrency: shared state, race conditions, ordering, idempotency
- [ ] Time: time zones, DST, clock skew, expiry
- [ ] Resources closed: files, connections, locks

## Security
- [ ] All external input validated and encoded for its destination
- [ ] Queries parameterized; no string-built SQL, shell, or HTML
- [ ] Authorization checked per object, not only per route
- [ ] No secrets, tokens, or personal data in code or logs
- [ ] File paths and URLs from users are constrained
- [ ] New dependencies are needed, maintained, and pinned

## Tests
- [ ] New behavior has tests; bug fixes have a regression test
- [ ] Tests assert outcomes, not implementation details
- [ ] No sleeps or reliance on external services without a fake

## Maintainability
- [ ] Names say what things are
- [ ] Functions do one thing and fit on a screen
- [ ] Comments explain why, not what
- [ ] No dead code, stray debug output, or commented-out blocks
- [ ] Duplication removed only when the abstraction is clear

## Operations
- [ ] Migrations are reversible or safe forward
- [ ] Config and feature flags documented
- [ ] Logging useful without noise; metrics for new failure modes
- [ ] Backward compatible with deployed clients, or a plan exists
