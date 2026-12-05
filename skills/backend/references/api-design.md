# API design and logic: advanced patterns

Basic REST vocabulary is assumed. This file covers the decisions that separate a durable API from a fragile one.

## 1. Choose the style

| Need | Pick | Notes |
|---|---|---|
| Public API, broad clients, caching | REST over HTTP with JSON | Use OpenAPI, resource-oriented design |
| Many clients need different shapes, deep graphs | GraphQL | Needs query cost limits, persisted queries, dataloaders to avoid N+1 |
| Internal service-to-service, low latency, strong contracts | gRPC with Protobuf | Streaming, code generation, evolve schemas with field numbers |
| Real-time updates to browsers | Server-Sent Events (one-way) or WebSocket (two-way) | Plan reconnection and resume (`Last-Event-ID`) |
| Event notifications to third parties | Webhooks | See section 8 |
| Type-safe full-stack TypeScript | tRPC or generated OpenAPI clients | Internal use |

## 2. Contract-first workflow
Write the OpenAPI description first, review it, generate server stubs or validators and client SDKs, run contract tests in CI (Schemathesis, Dredd, Pact for consumer-driven). Lint with Spectral. Diff the spec in CI to catch breaking changes (oasdiff, openapi-diff).

## 3. Errors: use Problem Details
RFC 9457 (which replaces RFC 7807) defines `application/problem+json`:
```json
{
  "type": "https://api.example.com/problems/insufficient-funds",
  "title": "Insufficient funds",
  "status": 422,
  "detail": "Balance 30.00 is lower than the 50.00 required.",
  "instance": "/payments/8f3a",
  "errors": [{ "pointer": "/amount", "reason": "exceeds_balance" }],
  "request_id": "req_01HV..."
}
```
`type` is a stable, documented identifier clients switch on. Never leak stack traces, SQL, or internal hostnames. Map validation failures to 422 (or 400) with field pointers. Use 409 for state conflicts, 412 for failed preconditions, 429 with `Retry-After`.

## 4. Pagination, filtering, sorting
- **Keyset (cursor) pagination** for large or changing collections: opaque cursor that encodes the last sort key and id, stable total order (add `id` as a tiebreaker), index to match. Offset pagination is acceptable only for small, mostly static data.
- Return `next_cursor` (and `prev_cursor` if needed). Cap `limit` (for example max 100). Avoid exact total counts on huge tables: offer `has_more`, or an approximate count on request.
- Filtering: `?status=open&created_after=2026-01-01`. Whitelist filterable and sortable fields, each backed by an index. Document operators (`gte`, `in`) consistently.
- Sorting: `?sort=-created_at,id`. Reject unknown fields.
- Field selection and expansion: `?fields=id,name`, `?expand=customer`. Cap expansion depth to prevent N+1 explosions.

## 5. Idempotency and retries
Clients retry on timeouts, so unsafe operations need protection.
```
POST /payments
Idempotency-Key: 7d9e2c...
```
Server logic:
1. Hash the request body and store `(key, user, request_hash)` with status `in_progress` in a unique-keyed table before doing work.
2. If the key exists and the hash matches: return the stored response (or 409 while still in progress). If the hash differs: return 422 (key reuse with a different payload).
3. After completion store the status code and body. Expire keys after 24 hours or more.
4. Do the side effect and the key update in the same transaction when possible, or use the outbox pattern for external effects.
PUT and DELETE are idempotent by definition: design them so.

## 6. Concurrency control
- **Optimistic concurrency with ETags:** return `ETag`, require `If-Match` on update, respond 412 if stale. Prevents lost updates from two editors.
- **Conditional GET:** `If-None-Match` returning 304 saves bandwidth.
- **Version column** in the database mirrors the ETag.
- For counters and balances use atomic SQL updates, not read-modify-write.

## 7. Long-running and bulk operations
- **Async jobs:** respond `202 Accepted` with `Location: /jobs/{id}`. `GET /jobs/{id}` returns `status` (`queued|running|succeeded|failed`), progress, and the result link. Let clients poll with `Retry-After` hints or subscribe to a webhook.
- **Bulk:** `POST /orders:batch` with per-item results (207-style) so partial failure is explicit. Limit batch size and make items individually idempotent.
- **Uploads:** pre-signed URLs to object storage, then a callback or confirm call. Resumable uploads (tus) for large files. Validate type and size server-side, scan for malware.
- **Exports:** generate asynchronously, deliver by expiring link.

## 8. Webhooks (sending)
- Sign each payload (HMAC-SHA-256 over timestamp + body), include the timestamp and an event id, and document verification with a replay window (for example 5 minutes).
- At-least-once delivery with retries and exponential backoff for up to days. Receivers dedupe by event id.
- Keep payloads small (id and type), let receivers fetch details, or include a versioned snapshot.
- Provide a delivery log, manual replay, and automatic disabling with notification after sustained failure.
- Receivers: verify the signature on the raw body, respond fast (2xx) and process asynchronously.

## 9. Rate limiting and quotas
| Algorithm | Behavior | Use |
|---|---|---|
| Fixed window | Simple, bursts at boundaries | Basic protection |
| Sliding window | Smoother, more state | Fair per-user limits |
| Token bucket | Allows bursts up to bucket size, steady refill | Most APIs |
| Leaky bucket | Smooth output rate | Protecting downstream |
| Concurrency limit | Cap in-flight requests | Expensive endpoints |
Implement in Redis (atomic Lua script or `INCR` with expiry) or at the gateway. Limit by API key, user, and IP separately, with stricter limits on auth endpoints. Return 429 with `Retry-After`, and communicate limits in headers (the IETF RateLimit header fields draft defines `RateLimit` and `RateLimit-Policy`; it is still a draft, so many APIs use `X-RateLimit-*` and some send both). Distinguish rate limits (short term) from quotas (billing period).

## 10. Versioning and deprecation
- Prefer additive evolution: new optional fields, new endpoints, tolerant readers. Clients must ignore unknown fields.
- Breaking changes need a new version: in the URL (`/v2/`) for simple public APIs, or in a header or date-based version (`Api-Version: 2026-12-04`) for fine-grained control.
- Deprecate with headers, documentation, direct notices to active users, and usage metrics per version before removal:
  - `Deprecation` (RFC 9745) carries a structured date: `Deprecation: @1735689600`, with an optional `Link: <...>; rel="deprecation"` to the migration notes.
  - `Sunset` (RFC 8594) carries an HTTP-date for the actual shutdown, plus `Link: <...>; rel="successor-version"` to the replacement.
  - Both are cheap to emit and show up in client logs without anyone reading a changelog.
- Keep a changelog and migration guide.

## 11. Security in API logic
- Authorize every object access (BOLA is the top API risk): `WHERE id = :id AND tenant_id = :tenant`.
- Do not trust client-supplied fields for roles, prices, or ownership: whitelist writable fields (avoid mass assignment).
- Limit response fields to what the caller may see (avoid excessive data exposure).
- Validate and cap sizes of bodies, arrays, nested depth, and string lengths.
- Protect against SSRF when fetching user-supplied URLs.
- Use consistent error timing and messages for authentication failures.
- Log security-relevant events with request ids. See the OWASP API Security Top 10 for the full list.

## 12. Performance and caching
- HTTP caching: `Cache-Control: private|public, max-age`, `ETag`, `Vary`. Use `stale-while-revalidate` for read-mostly resources.
- Compress responses (gzip or brotli), enable HTTP/2 or HTTP/3, keep connections alive.
- Avoid chatty APIs: provide batch reads and `expand`. For GraphQL use dataloaders and query cost analysis.
- Measure p95 and p99 latency per endpoint and track by status class.

## 13. Documentation and developer experience
OpenAPI reference plus guides for authentication, pagination, errors, idempotency, rate limits, and webhooks. A runnable example per endpoint, SDKs generated from the spec, a sandbox environment with test data, and a changelog. Error messages that tell the developer what to do next.

## 14. Business logic structure
- Keep controllers thin: parse and validate, call a service function, map results to responses.
- Put rules in a domain layer that does not know about HTTP or the database driver. This makes rules testable.
- Model state machines explicitly (allowed transitions, guards). Reject illegal transitions with 409.
- Wrap multi-step changes in one transaction. Publish domain events through the outbox so other services react reliably.
- Make side effects (emails, payments) asynchronous and idempotent.
- Use feature flags and dark launches for risky logic.
