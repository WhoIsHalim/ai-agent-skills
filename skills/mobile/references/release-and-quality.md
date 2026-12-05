# Mobile release and quality

The store is a gate you cannot bypass, and users keep old versions for months. Treat every release as a contract with versions you cannot see.

## Versioning

- `versionName` / `CFBundleShortVersionString`: what users and the store see. Semantic and human.
- `versionCode` / `CFBundleVersion`: monotonic integer, never reused. Build numbers automate this.
- Tag the release in git with the same number, and keep a changelog per release.

## Staged rollout

1. Ship to internal testers (TestFlight / Play internal track).
2. 1-5% production, hold for 24 hours, watch crash-free sessions and ANR.
3. 20%, then 50%, then 100%. Halt on a threshold you set in advance, not on instinct.
4. Keep the previous binary's server contract working for at least the rollout window; you cannot force an upgrade.

Feature flags cover what a rollout cannot: a bad feature behind a flag can be switched off in seconds, while a bad binary takes days.

## Store review gotchas

- **Account deletion:** both stores require an in-app path to delete an account if you allow account creation.
- **Sign in with Apple:** required when you offer third-party sign-in, with narrow exceptions.
- **Payments:** digital goods sold in the app generally require in-app purchase; physical goods and services do not.
- **Permissions:** every permission needs a purpose string that explains the user benefit, in the user's language.
- **Privacy:** iOS requires a privacy manifest (`PrivacyInfo.xcprivacy`) declaring required-reason APIs and data collection; Play requires a Data safety form. Both are review blockers when wrong. Check the current requirements before each submission.
- **Target API level:** Play requires a recent target API level each year. An old target fails upload, not review, which surprises teams late.
- **Screenshots and metadata** must match the shipped app; misleading metadata is a rejection reason.

## Quality metrics worth alerting on

| Metric | Why | Rough threshold to start from |
|---|---|---|
| Crash-free sessions | The only health number users feel | Below 99.5% page someone |
| ANR rate (Android) | Frozen UI is a crash users remember | Above 0.5% investigate |
| Cold start (p90) | First impression, and a store ranking factor | Under 2 s on mid-range, under 4 s on low-end |
| Slow frames / frozen frames | Scroll and transition quality | Under 5% of frames |
| API error rate per screen | Distinguishes app bugs from backend incidents | Alert on a step change, not a fixed number |

## Release checklist

- Version bumped, build number monotonic, changelog written.
- Migrations and API changes deployed **before** the app release that needs them, and old clients still work.
- Deep links and push tested on a device with the app already installed and one without.
- Offline path tested by turning on airplane mode mid-flow.
- Accessibility pass: dynamic type at maximum, screen reader labels on icon-only buttons, contrast in both themes.
- Crash and ANR alerts routed to a human, with a named rollback owner.
