# Backend example

A reference API in about 380 lines of standard-library Python. It is not a framework and not a template for production: it is the HTTP contract decisions you would otherwise copy from a blog post, written out so you can read them.

```bash
python3 server.py --port 8000
```

## Walk through it

```bash
# list (keyset pagination, rate-limit headers on every response)
curl -i 'localhost:8000/v1/orders?limit=2' -H 'X-Api-Key: demo'

# create, with an idempotency key
curl -i -X POST localhost:8000/v1/orders \
  -H 'Idempotency-Key: 8f14e45f' -H 'Content-Type: application/json' \
  -d '{"customer":"Nadia","amount_cents":4200,"currency":"EGP"}'

# send the same request again: same body, Idempotent-Replayed: true, no second order
curl -i -X POST localhost:8000/v1/orders \
  -H 'Idempotency-Key: 8f14e45f' -H 'Content-Type: application/json' \
  -d '{"customer":"Nadia","amount_cents":4200,"currency":"EGP"}'

# validation failure: application/problem+json with per-field errors
curl -i -X POST localhost:8000/v1/orders \
  -H 'Idempotency-Key: bad-1' -d '{"customer":"","amount_cents":-5}'

# read one, then update it with the ETag you were given
curl -i localhost:8000/v1/orders/ord_000001
curl -i -X PATCH localhost:8000/v1/orders/ord_000001 \
  -H 'If-Match: W/"ord_000001-1"' -d '{"amount_cents":999}'

# a deprecated route that announces its own end date
curl -i localhost:8000/v1/legacy-orders
```

## The decisions, and why

**Errors are a contract, not a string.** Every failure returns `application/problem+json` with `type`, `title`, `status` and `detail`, per RFC 9457 (which replaces RFC 7807). Validation failures add an `errors` array of `pointer`/`code`/`detail`, so a client can highlight the field instead of parsing English.

**Pagination is a cursor, not an offset.** The cursor is the last row's `(created_at, id)`, base64-encoded. Offset paging shifts under inserts and gets slower as the offset grows; this one stays stable and stays an index seek.

**POST is idempotent when the client says so.** `Idempotency-Key` is required here, and a replay returns the original status and body with `Idempotent-Replayed: true`. Without it, every retry after a timeout is a duplicate order.

**Updates are optimistic.** `GET` returns an `ETag`; `PATCH` requires `If-Match`. A missing precondition is `428`, a stale one is `412` with the current ETag in the body. This is the cheapest correct answer to two editors on one record.

**Rate limits are visible.** A token bucket per API key, reported with `RateLimit-Policy` and `RateLimit` (the IETF draft header fields), and a `429` that carries `Retry-After`. A client that can see its budget can back off correctly.

**Deprecation is signalled in headers.** The legacy route returns `Deprecation` (RFC 9745, a structured `@timestamp`) and `Sunset` (RFC 8594, an HTTP-date) plus a `Link` to the successor. A client that never reads changelogs can still see the deadline in its own logs.

## What is missing on purpose

- **No database.** The `Store` class is the seam. Swap it for SQL and nothing above it changes, which is the point.
- **No auth.** `X-Api-Key` is only a bucket key. Real auth is in the `auth-and-sessions` reference.
- **No OpenAPI file.** The contract lives in the code here; in a real service the spec comes first.
- **No persistence for idempotency keys.** They live in memory, so a restart forgets them. Production stores them with the response, keyed by key plus request hash, with a TTL.
- **Single process.** The rate limiter and store are in-process, so they do not survive a second instance. Move both to Redis when you scale out.
