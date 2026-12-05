# CI/CD pipeline design

A pipeline is a product with users: the people waiting on it. Optimise for time to signal, then for safety.

## Stage order

```
lint + typecheck  →  unit tests  →  build artifact  →  integration tests  →  staging deploy  →  smoke  →  production
     30-60s            1-3 min       2-4 min          3-10 min             1-2 min        30s       progressive
```

Rules that keep it fast:

- **Fail the cheapest check first.** Lint and typecheck before tests, tests before build.
- **Cache what is deterministic.** Package manager cache keyed by lockfile hash; build cache keyed by source hash; Docker layer cache. A cache miss should be visible, not silent.
- **Shard tests when the suite passes two minutes.** `--shard=x/y` for Playwright, `--split` for pytest, parallel jobs for other runners. Shard by measured time, not file count.
- **Run independent jobs in parallel** and only gate the merge on the ones that matter.
- **Cancel superseded runs.** A new push to the same branch should kill the previous run.
- **Keep one slow lane** (nightly: full matrix, security scan, load test) out of the merge path.

## Artifact promotion

1. Build once: `myapp:1.4.2-<git sha>`, pushed to a registry with immutable tags.
2. Test that exact artifact.
3. Promote the same digest to staging, then production. Never rebuild.
4. Record the digest next to the deploy event, so "what is running?" has a precise answer.

## Environment parity

Same container, same runtime flags, different config and data. Differences that bite: timezone, locale, TLS termination, proxy headers, database version, file storage. Keep the list short and documented.

## Database changes in a pipeline

| Change | Safe path |
|---|---|
| Add nullable column | Deploy migration, then code that uses it |
| Add NOT NULL | Add nullable, backfill in batches, add constraint `NOT VALID` then validate |
| Rename column | Add new, dual-write, backfill, switch reads, drop old in a later release |
| Add index | `CREATE INDEX CONCURRENTLY`, outside a transaction |
| Drop column | Stop reading it in one release, drop it in the next |
| Data migration | Separate job, batched, resumable, with a progress metric |

Run migrations as their own step with a timeout and a lock, never inside the app's startup path on every instance.

## Rollback

- **Stateless service:** redeploy the previous digest. Practise it.
- **Schema change:** the previous binary must still work. If it cannot, the deploy is not reversible and needs a forward fix plan.
- **Feature flag:** instant, and the reason to put risky behaviour behind one.
- **Data damage:** a restore is the last resort; know the recovery point objective before you need it.

## Security in the pipeline

- Least-privilege tokens per job; no long-lived cloud keys in CI.
- Pin third-party actions and images by digest, not by tag.
- Do not run fork pull requests with secrets or a writable token.
- Sign artifacts and verify signatures before deploy if the supply chain matters to you.
- Scan dependencies and images, but fail the build only on what you will actually fix; an ignored scanner is worse than none.
