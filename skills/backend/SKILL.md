---
name: backend
description: Design and implement backend services and APIs: data models, endpoints, auth, errors, and reliability. Use when building or reviewing server-side code, REST or RPC APIs, database schemas, background jobs, or service integrations.
---

# Backend engineering

Build services that are boring to operate: predictable contracts, safe data handling, clear failure behavior.

## 1. Clarify before designing

Establish: who calls this (browser, mobile, other services), expected load, data sensitivity, consistency needs, and what already exists in the repo. Match the existing language, framework, and conventions unless there is a strong reason not to.

## 2. Model the data first

- List entities and the relationships between them. Choose primary keys deliberately (UUIDv7 or bigint sequences; avoid exposing sequential ids where enumeration matters).
- Normalize by default. Denormalize only for a measured read need.
- Enforce rules in the database: NOT NULL, UNIQUE, foreign keys, CHECK constraints.
- Add indexes for actual query patterns, and confirm with the query planner. Every index slows writes.
- Make migrations forward-only, small, and safe to run during deploys (add nullable column, backfill, then enforce).
- Store money as integer minor units or decimal, never float. Store timestamps in UTC.

## 3. Design the API

See `references/api-design.md` for conventions. Short version:
- Resource-oriented URLs, correct verbs, correct status codes.
- Validate input at the boundary and reject unknown or malformed fields with a clear error.
- Paginate every list. Prefer cursor pagination for large or changing sets.
- Make unsafe retries safe: idempotency keys on create-style POSTs.
- Version deliberately. Additive changes are not breaking; removals and meaning changes are.

## 4. Authentication and authorization

- Authenticate with a proven mechanism (session cookies with SameSite and HttpOnly, or short-lived tokens). Never roll your own crypto.
- Hash passwords with argon2id, scrypt, or bcrypt.
- Authorize on the server for every request, at the object level, not only the route. Check that this user may touch this record.
- Keep secrets in a secret manager or environment, never in the repo or logs.

## 5. Errors, logging, and observability

- Return a consistent error shape with a stable machine code and a human message. Do not leak stack traces or SQL.
- Log structured events with a request id. Never log secrets, tokens, or full personal data.
- Expose health and readiness endpoints. Emit metrics for latency, error rate, and saturation.

## 6. Reliability

- Set timeouts on every outbound call. Retry only idempotent operations, with exponential backoff and jitter. Cap retries.
- Use transactions around multi-step writes. Keep them short.
- Push slow or fallible work to a queue with retries and a dead-letter path. Make handlers idempotent.
- Apply rate limits and request size limits.
- Shut down gracefully: stop accepting work, finish in-flight requests.

## 7. Performance

Measure before optimizing. Look first for N+1 queries, missing indexes, unbounded result sets, and chatty network calls. Cache with a clear invalidation story and a TTL.

## 8. Done means

Tests cover the happy path, validation failures, authorization failures, and one failure of each dependency. The migration runs on a copy of realistic data. The README or API docs describe how to run it and call it.
