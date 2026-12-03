# API design conventions

## URLs and verbs
- Nouns, plural, lowercase: `/orders`, `/orders/{id}`, `/orders/{id}/items`.
- GET reads (safe, cacheable). POST creates or triggers an action. PUT replaces. PATCH updates part. DELETE removes.
- Actions that do not fit a resource get an explicit sub-resource: `POST /orders/{id}/cancel`.

## Status codes
| Code | Use |
|---|---|
| 200 | Success with body |
| 201 | Created, with `Location` header |
| 204 | Success, no body |
| 400 | Malformed request |
| 401 | Not authenticated |
| 403 | Authenticated but not allowed |
| 404 | Not found (also use to avoid revealing existence) |
| 409 | Conflict with current state |
| 422 | Well-formed but fails validation |
| 429 | Rate limited, include `Retry-After` |
| 5xx | Server fault, never caused by client input alone |

## Error shape
```json
{
  "error": {
    "code": "validation_failed",
    "message": "email is not a valid address",
    "fields": [{ "field": "email", "reason": "invalid_format" }],
    "request_id": "req_123"
  }
}
```
Codes are stable strings clients can branch on. Messages may change.

## Pagination
Cursor style: `GET /orders?limit=50&cursor=abc` returns `{ "data": [...], "next_cursor": "def" }`. Cap `limit`. Sort on a stable, indexed key.

## Idempotency
For POSTs that create or charge, accept an `Idempotency-Key` header. Store the key with the response for a retention window and return the stored response on replay.

## Compatibility
Safe: adding optional fields, new endpoints, new enum values clients are told to tolerate. Breaking: removing or renaming fields, changing types or meaning, tightening validation. Introduce breaking changes under a new version and announce a deprecation date.

## Documentation
Publish an OpenAPI description. Include an example request and response for every endpoint, and the auth method.
