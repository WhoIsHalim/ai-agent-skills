---
name: testing-qa
description: Plan and write automated and manual tests, find edge cases, and debug failures. Use when asked to add tests, improve coverage, design a test plan, reproduce a bug, or fix flaky tests.
---

# Testing and QA

Tests exist to give fast, trustworthy answers about whether the software works.

## 1. Decide what to test

List behaviors, not functions. For each: the normal case, the boundaries, invalid input, and failure of each dependency. Rank by risk (money, data loss, security, high traffic) and test the riskiest first.

## 2. Pick the right level

| Level | Use for | Traits |
|---|---|---|
| Unit | Pure logic, parsing, calculations | Fast, no I/O |
| Integration | Database, queues, HTTP between components | Real dependencies where cheap |
| End to end | A few critical user journeys | Slow, keep the count small |
| Manual / exploratory | New features, usability, odd paths | Time-boxed, notes kept |

Prefer many unit tests, fewer integration tests, and a handful of end to end tests.

## 3. Write good tests

- Name tests for the behavior: `rejects_expired_token`, not `test1`.
- Arrange, act, assert. One reason to fail per test.
- Assert outcomes users or callers see, not private implementation.
- Keep tests independent and order-free. Each sets up its own data.
- Use fakes for the network, clock, and randomness so runs are deterministic.
- Add a regression test for every bug before fixing it. Watch it fail, then pass.

See `references/edge-case-catalog.md` for inputs that commonly break things.

## 4. Reproduce and debug

1. Reproduce the failure reliably and reduce it to the smallest case.
2. Form a hypothesis, then test it with a log, assertion, or debugger. Change one thing at a time.
3. Fix the cause, not the symptom. Add the regression test.
4. Re-run the wider suite.

## 5. Flaky tests

Common causes: shared state, time and sleeps, ordering, network, randomness, concurrency. Fix by isolating state, injecting the clock, waiting on conditions instead of fixed delays, and seeding randomness. Quarantine a flaky test only with a tracked issue.

## 6. Manual test plan format

Scope, environment, test cases (steps, expected result), risks, and exit criteria. Record actual results with build version, and file bugs with steps, expected, actual, and evidence.

## 7. Coverage

Coverage shows what is untested, not what is well tested. Use it to find gaps, not as a target to game. Mutation testing, where available, checks whether tests actually detect changes.
