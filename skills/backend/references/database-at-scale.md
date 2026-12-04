# Database design for large projects

Examples use PostgreSQL. Most ideas carry over to MySQL and others with different syntax. Measure with real data volumes before and after every change.

## 1. Schema design decisions

### Keys
| Choice | Use when | Watch out |
|---|---|---|
| `bigint` identity | Single database, internal ids | Guessable. Do not expose it if enumeration matters |
| UUIDv4 | Need unguessable ids, client-generated | Random inserts fragment B-tree indexes, larger keys |
| UUIDv7 / ULID (time-ordered) | Distributed ids with insert locality | Leaks creation time |
| Natural key | Truly immutable and unique (ISO country code) | Emails and names change: use a surrogate key plus a unique constraint |
Expose a public id (UUID or short opaque id) and keep the internal bigint for joins when you want both.

### Modeling patterns
- **Multi-tenancy:** (a) shared tables with `tenant_id` on every row, composite indexes leading with `tenant_id`, enforced with row-level security; (b) schema per tenant for strong isolation and moderate tenant counts; (c) database per tenant for regulated or very large tenants. Start with (a) unless isolation requirements say otherwise. Every query and unique constraint includes `tenant_id`.
- **Hierarchies:** adjacency list (`parent_id`) with recursive CTEs for most cases. Use `ltree` or a closure table when you query subtrees constantly.
- **Many-to-many:** a join table with a composite primary key and an index in the reverse direction.
- **Status workflows:** a `status` column with a CHECK constraint or enum, plus an append-only `status_history` table for audit. Add `updated_at` via trigger or application code.
- **Polymorphic references:** avoid generic `(type, id)` columns without foreign keys. Prefer separate nullable FKs with a CHECK that exactly one is set, or separate join tables.
- **JSONB:** for sparse, schemaless attributes you rarely filter on. If you filter or join on a key often, promote it to a column. Index with GIN, or an expression index for one key.
- **Soft delete:** adds `deleted_at` filters everywhere and breaks unique constraints. Use partial unique indexes (`WHERE deleted_at IS NULL`), or archive rows to a separate table instead.
- **Money:** integer minor units plus currency code, or `numeric(19,4)`. Never float.
- **Time:** `timestamptz` in UTC. Store the user's time zone name separately if you need local-time semantics.
- **Audit and history:** append-only event tables or temporal tables. For event sourcing, snapshot to limit replay.
- **Counters and aggregates:** do not `COUNT(*)` huge tables on each request. Maintain counters transactionally, in a materialized view, or in a cache with an approximate fallback.
- **Time series:** partition by time, use BRIN indexes, consider TimescaleDB or a columnar store for heavy analytics.
- **Full-text and search:** Postgres full-text (`tsvector` + GIN) or `pg_trgm` for fuzzy match covers many needs. Move to OpenSearch or Elasticsearch, Typesense, or Meilisearch for relevance tuning, facets, and large corpora. Keep the database as the source of truth and index asynchronously.

## 2. Indexing in depth

| Index type | Use | Example |
|---|---|---|
| B-tree (default) | Equality, range, sort | `CREATE INDEX ON orders (tenant_id, created_at DESC)` |
| Composite | Match query shape: equality columns first, then range or sort | `(tenant_id, status, created_at)` |
| Partial | Index a hot subset, smaller and faster | `... WHERE status = 'pending'` |
| Covering (`INCLUDE`) | Index-only scans | `(user_id) INCLUDE (total, status)` |
| Expression | Query on a function | `(lower(email))` |
| GIN | JSONB, arrays, full-text, trigram | `USING gin (attrs jsonb_path_ops)` |
| BRIN | Huge append-ordered tables (time series) | tiny index, coarse |
| GiST / SP-GiST | Geometry, ranges, nearest-neighbor | PostGIS |
| Unique / partial unique | Enforce rules | `UNIQUE (tenant_id, slug) WHERE deleted_at IS NULL` |

Rules:
- Leftmost-prefix rule: `(a, b, c)` helps queries on `a`, `a,b`, `a,b,c`, not `b` alone.
- Match sort direction and order to avoid sorts. Index the columns of `ORDER BY ... LIMIT` queries with their filters.
- Foreign keys are not indexed automatically in Postgres. Index them.
- Every index costs write time, storage, and vacuum work. Find unused ones with `pg_stat_user_indexes`.
- Build on live tables with `CREATE INDEX CONCURRENTLY` (cannot run inside a transaction). Check for invalid indexes afterward.
- Low-selectivity columns (booleans) are poor index candidates unless partial.

## 3. Reading and tuning queries
1. Find the slow queries: `pg_stat_statements` (total time, mean, calls), slow query log, APM traces.
2. `EXPLAIN (ANALYZE, BUFFERS)` on realistic data. Compare estimated and actual rows: large gaps mean stale statistics (`ANALYZE`), or correlated columns (extended statistics).
3. Red flags: sequential scan on a big table with a selective filter, nested loop with huge row counts, sort spilling to disk, many shared buffer reads.
4. Fixes in order: rewrite the query, add or reshape an index, reduce data returned, denormalize deliberately, cache, then scale hardware.
5. Pagination: keyset beats offset.
```sql
SELECT id, created_at, title FROM posts
WHERE (created_at, id) < (:last_created_at, :last_id)
ORDER BY created_at DESC, id DESC LIMIT 50;   -- index (created_at DESC, id DESC)
```
6. Batch writes: multi-row `INSERT`, `COPY` for bulk loads, upserts with `ON CONFLICT`.
7. Avoid per-row functions in `WHERE` that defeat indexes (`WHERE date(created_at) = ...`): use ranges.

## 4. Transactions, isolation, and locks
- Default `READ COMMITTED` is fine for most work. Use `REPEATABLE READ` or `SERIALIZABLE` when you need consistent multi-statement reads or must prevent write skew, and be ready to retry on serialization failures.
- Prevent lost updates: `UPDATE ... SET qty = qty - 1 WHERE id = :id AND qty > 0`, optimistic `version` columns, or `SELECT ... FOR UPDATE`.
- Work queue in the database:
```sql
SELECT id FROM jobs WHERE state = 'queued' ORDER BY id
FOR UPDATE SKIP LOCKED LIMIT 10;
```
- Lock order consistently to avoid deadlocks. Keep transactions short, never hold one across a network call.
- Use advisory locks for cross-process coordination (`pg_advisory_xact_lock`).
- Set `lock_timeout` and `statement_timeout` for migrations and request paths.

## 5. Safe migrations on big tables

| Change | Safe approach |
|---|---|
| Add nullable column | Direct. Adding with a constant default is fast in modern Postgres (11+), still check your version |
| Add NOT NULL | Add column, backfill in batches, add `CHECK (col IS NOT NULL) NOT VALID`, `VALIDATE CONSTRAINT`, then set NOT NULL |
| Add foreign key | `ADD CONSTRAINT ... NOT VALID`, then `VALIDATE CONSTRAINT` (lighter lock) |
| Add index | `CREATE INDEX CONCURRENTLY` |
| Rename column or table | Expand and contract: add new, dual write, backfill, switch reads, drop old a release later |
| Change type | New column, backfill, swap. Avoid table rewrites during peak |
| Drop column | Stop reading and writing first, deploy, then drop |
| Large backfill | Batches of 1k to 10k rows, sleep between, resumable, idempotent, monitor replication lag |
Tools: Flyway, Liquibase, Alembic, Prisma Migrate, Atlas, gh-ost or pt-online-schema-change for MySQL. Run migrations from CI as a separate step. Set `lock_timeout` (for example 3 s) and retry, so a queued DDL lock does not block all traffic.

## 6. Connections and pooling
- Each Postgres connection is a process with real memory cost. Hundreds of app instances cannot each hold 20 connections.
- Use a pooler (PgBouncer, pgcat, or the managed one from your provider). Transaction pooling gives the best multiplexing but breaks session state (session-level advisory locks, `SET`, some prepared statement setups): check your pooler's documentation for the supported features.
- Size pools: app pool small (for example 10 to 30 per instance), total connections under the database limit with headroom for migrations and admin.

## 7. Scaling path (do the cheap things first)
1. Fix queries and indexes. 2. Cache hot reads. 3. Scale up the instance. 4. Add read replicas for read-heavy load. 5. Partition large tables. 6. Offload analytics. 7. Shard only when a single writer is the proven limit.

- **Read replicas:** asynchronous, so reads can be stale. Route reads that need your own writes to the primary, or use session stickiness after a write.
- **Partitioning:** declarative range partitions by time (drop old partitions instead of `DELETE`), list partitions by tenant, hash partitions for even spread. Queries must include the partition key to prune. Automate partition creation (`pg_partman`).
- **Sharding:** pick a shard key with high cardinality and even access (tenant id, user id). Avoid cross-shard transactions and joins. Use Citus, Vitess, or application-level routing. Plan resharding from the start. It is expensive: delay it.
- **Archival:** move cold data to cheaper storage with a retrieval plan.
- **OLTP vs OLAP:** run analytics on a replica, a warehouse (BigQuery, Snowflake, ClickHouse), or a columnar extension, fed by change data capture (Debezium) or batch exports.
- **Choosing a datastore:**

| Need | Pick |
|---|---|
| General relational with integrity | PostgreSQL, MySQL |
| Very high write throughput, key access, global scale | DynamoDB, Cassandra, ScyllaDB |
| Flexible documents, one aggregate per read | MongoDB, Postgres JSONB |
| Cache, rate limits, queues, leaderboards | Redis, Valkey |
| Graph traversals | Neo4j, or Postgres recursive queries for small graphs |
| Analytics scans | ClickHouse, BigQuery, Snowflake |
| Search relevance | OpenSearch, Typesense, Meilisearch |
Default to one relational database until a measured need says otherwise.

## 8. Caching layers

| Layer | Examples | Good for | Risk |
|---|---|---|---|
| Browser and CDN | `Cache-Control`, `ETag`, `stale-while-revalidate` | Public, static, or semi-static responses | Purging, caching private data by mistake (`Vary`, `private`) |
| Application cache | Redis, in-process LRU | Computed or joined results, sessions | Staleness, invalidation bugs |
| Query result cache | Materialized views | Heavy aggregates | Refresh cost and lag |
| Database buffer cache | Automatic | Hot pages | Size memory for the working set |

Patterns: cache-aside (read through the cache, populate on miss) is the default. Write-through for read-after-write needs. Invalidate on write by key or by tag, or use short TTLs where staleness is fine. Prevent stampedes with request coalescing (single-flight), jittered TTLs, and serving stale while refreshing. Namespace keys with a version (`user:v3:123`) so schema changes do not read old shapes. Never cache per-user data under a shared key. Track hit rate and memory evictions.

## 9. Data integrity and operations
- Constraints first, application checks second.
- Idempotent writes via unique keys (`INSERT ... ON CONFLICT DO NOTHING`).
- Backups with tested restores and point-in-time recovery. Write down RPO and RTO.
- Monitor: connections, replication lag, bloat, long transactions, lock waits, cache hit ratio, disk growth, slow queries.
- Run `VACUUM` and autovacuum tuning on high-churn tables. Watch transaction id wraparound.
- Encrypt at rest and in transit, restrict network access, rotate credentials, least-privilege roles (separate migration, app, and read-only roles).
- Mask or synthesize data in non-production environments.
