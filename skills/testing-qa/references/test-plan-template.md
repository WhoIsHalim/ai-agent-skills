# Test plan template

## 1. Scope
Feature, build or version, out of scope, assumptions.

## 2. Risks (rank by impact times likelihood)
| Risk | Impact | Likelihood | Mitigation (test type) |
|---|---|---|---|

## 3. Test design
| ID | Area | Scenario | Type | Data | Expected |
|---|---|---|---|---|---|
Cover: happy paths, boundaries, invalid input, permissions and tenant isolation, concurrency, failure of each dependency, upgrade and migration, localization (including right-to-left), accessibility, performance, security abuse cases.

## 4. Environments and data
Environments, versions, devices and browsers, seed data, feature flags, third-party sandboxes.

## 5. Entry and exit criteria
Entry: build deployed, smoke tests pass. Exit: no blockers or critical bugs open, all high-risk scenarios executed, performance within SLOs, sign-offs recorded.

## 6. Schedule and owners
Who tests what, by when, who triages bugs, and the daily status channel.

## 7. Reporting
Executed versus planned, pass rate, open bugs by severity, risk summary, go or no-go recommendation with reasons.
