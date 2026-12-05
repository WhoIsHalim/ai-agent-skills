# Mobile skill card

Shipping an app on a constrained runtime with an approval gate in front of every release.

## When to use

- Choosing native, React Native, Flutter or a PWA.
- Screen architecture, lists and images that stay smooth.
- Offline sync, push, deep links.
- Store release, staged rollout, crash and startup budgets.

## When not to use

- Web-only responsive work: `web-design`.
- Backend services: `backend`.
- Store marketing copy and ASO: `content-creation`.

## Inputs you need

Target platforms and minimum OS versions, the offline requirement, the data that must survive a reinstall, push and deep-link needs, and the release cadence the team can support.

## Outputs to expect

A framework decision with the reason, screen and navigation structure, a data and sync strategy including conflict resolution, a release plan with staged rollout and rollback, and budgets for startup, crash-free rate and app size.

## Files in this skill

| File | Use it for |
|---|---|
| `references/react-native-patterns.md` | Lists, images, navigation, state, native modules |
| `references/offline-and-sync.md` | Local store, sync queue, conflicts, background refresh |
| `references/release-and-quality.md` | Store review, rollout, crash triage, startup budget |

## Limits

Store policy changes without notice; anything quoted here is dated in `CLAIMS.md` and should be re-read before a submission. Device performance needs a real device, not a simulator.

## Right and wrong

**Wrong:** "Use a `ScrollView` with a `map` for the feed."
**Why:** every row mounts at once; it stutters at 50 items and dies at 500.
**Right:** "`FlatList` with `keyExtractor`, `getItemLayout` for fixed heights, `windowSize` tuned, and images sized to the rendered box."

**Wrong:** "Sync on app open."
**Why:** a user who opens the app offline gets an empty screen and a lost draft.
**Right:** local-first writes with a queue that flushes on reconnect, per-record versioning, and a conflict rule the UI can explain.

## Verification

- Profile on a mid-range Android device: startup to interactive, jank on scroll, memory after ten minutes.
- Airplane mode test: create, edit, delete, then reconnect.
- Crash-free sessions and ANR rate from the store console after rollout.
