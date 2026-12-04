# Authentication, sessions, and tokens

## Passwords (OWASP Password Storage guidance)
- Use Argon2id with at least 19 MiB memory, 2 iterations, parallelism 1.
- If Argon2id is unavailable: scrypt with cost 2^17, block size 8, parallelism 1.
- Legacy bcrypt: work factor 10 or more, and note the 72-byte input limit.
- If FIPS-140 is required: PBKDF2-HMAC-SHA-256 with 600,000 or more iterations.
- Use a unique salt per password (libraries do this for you). Never encrypt passwords for later recovery; hash them.
- Do not impose composition rules that push users to weak patterns. Allow long passphrases, check against known-breached lists, and support password managers and MFA.

## Sessions (OWASP Session Management guidance)
- Session ids come from a cryptographically secure random generator with at least 64 bits of entropy.
- Cookie flags: `Secure`, `HttpOnly`, `SameSite=Lax` or `Strict`. Scope with `Path` and avoid wide `Domain`.
- Issue a new id at login and privilege change. Invalidate server-side at logout.
- Apply an idle timeout and an absolute timeout suited to the risk.
- State-changing requests need CSRF defense: SameSite cookies plus anti-CSRF tokens, or custom headers for API-only flows.

## Tokens (JWT and similar)
- Prefer opaque server-side sessions for browser apps. Use JWTs when you need stateless service-to-service claims.
- Verify signature, algorithm (pin it, never accept `none`), `iss`, `aud`, `exp`, `nbf`. Follow RFC 8725 (JWT best current practices).
- Keep access tokens short-lived. Rotate refresh tokens and detect reuse. Store them where scripts cannot read them (HttpOnly cookie) for browsers.
- Revocation needs state: keep a deny list or short lifetimes.

## OAuth 2.0 and OpenID Connect
Use an established library or provider. Use the authorization code flow with PKCE for public clients. Validate `state` and `nonce`. Exact-match redirect URIs. Request the least scope.

## Authorization
- Centralize policy: roles for coarse access, ownership or attribute checks for objects, enforced in one layer.
- Deny by default. Log denials.
- Test authorization with a matrix: each role against each endpoint, plus "user A requests user B's object".

## Account safety features
Rate limit and lock out gradually on repeated failures, send alerts on new devices, support MFA (TOTP or passkeys), and make recovery flows as strong as login.

## CORS
CORS is a browser relaxation, not access control. Allow explicit origins, never reflect arbitrary `Origin` with credentials, and keep `Access-Control-Allow-Credentials` off unless needed.
