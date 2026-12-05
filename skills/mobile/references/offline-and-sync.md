# Offline first and sync

Mobile networks drop, tunnel, and lie. Offline first is not a feature; it is the default state your app returns to.

## Decide the offline contract per screen

| Contract | Meaning | Fits |
|---|---|---|
| Read-only cache | Show the last successful response, greyed if stale | Feeds, catalogs, dashboards |
| Optimistic write | Apply locally, queue, reconcile later | To-do items, drafts, reactions, likes |
| Deferred write | Queue with an explicit "will send" state | Form submissions, photos, field data |
| Blocked | Refuse the action with a clear reason | Payments, seat selection, stock reservation |

Write the contract down for each screen. The bug is rarely the queue; it is a screen that silently pretended to succeed.

## Local storage choice

| Need | Use |
|---|---|
| Key-value, small, fast | MMKV or AsyncStorage |
| Relational, queryable, grows | SQLite (expo-sqlite, or WatermelonDB for large datasets with change tracking) |
| Encrypted secrets, tokens | Keychain / Keystore via a secure store library |
| Files, images, media | File system with a size cap and eviction |

Never put tokens in plain SQLite or AsyncStorage. Never let the local database grow unbounded: cap it, evict oldest, and tell the user what is cached.

## The sync queue

1. **Every write gets a client id** (UUID) at creation. That id is the idempotency key the server sees, so a retry after a timeout cannot duplicate.
2. **Queue is durable.** Persist the operation, not the intent: entity, fields, client id, attempt count, created time.
3. **Ordering matters per entity, not globally.** Two edits to one record must apply in order; unrelated records can sync in parallel.
4. **Retries back off** (1s, 2s, 4s... capped), and classify failures: 4xx means fix or drop, 5xx and timeouts mean retry, 401 means refresh once then stop.
5. **Success is a server ack**, not a 200 from a proxy. Reconcile the local row with the server version the ack returns.
6. **A tombstone is a delete.** Hard-deleting locally before the server acks loses the delete on the next pull.

## Conflict policy

Pick one per field class, and say it in the UI when it is visible to the user:

- **Last write wins by server clock.** Simple, loses data silently. Fine for preferences.
- **Last write wins by client clock.** Broken by device clock skew; avoid.
- **Version check (ETag or `updated_at`).** Server rejects the stale write, client refetches and re-applies or asks. Correct default.
- **Field-level merge.** Best for long forms edited on two devices; needs a per-field timestamp or a CRDT, and real complexity.
- **Server authoritative.** Client submits, server decides, client re-reads. Right for inventory, pricing, money.

## Background work

- iOS background execution is opportunistic; you cannot promise a sync time. Schedule with the platform's background task API and always sync on foreground as well.
- Android has Doze and battery restrictions. Use WorkManager-style scheduling and expect delays.
- Never make the UI depend on a background sync having run.

## Testing offline

1. Airplane mode mid-flow, then restore: nothing is lost, nothing duplicates.
2. Two devices, same record, edited offline: the conflict policy runs and the user can tell what happened.
3. Token expiry while offline: the queue waits, then refreshes once, then asks for sign-in without dropping the queue.
4. Kill the app mid-sync: on relaunch the queue resumes and does not replay completed work.
