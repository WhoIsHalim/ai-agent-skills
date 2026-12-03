# Secure coding reference

Aligned with the themes of the OWASP Top 10. Always check the current OWASP lists for updates.

## Injection
Bad: building a query with string concatenation.
```python
cur.execute("SELECT * FROM users WHERE email = '" + email + "'")
```
Good: parameters.
```python
cur.execute("SELECT * FROM users WHERE email = %s", (email,))
```
Same rule for shell (pass argument arrays, avoid shell=True), LDAP, NoSQL, and templates.

## Cross-site scripting
Encode on output for the exact context (HTML, attribute, JavaScript, URL). Prefer frameworks that escape by default. Use a Content-Security-Policy as a second layer. Sanitize user HTML with a maintained library.

## Broken access control
Check ownership on every object: `WHERE id = ? AND owner_id = current_user`. Deny by default. Do not trust ids, roles, or prices from the client.

## Authentication and sessions
Rate limit and monitor logins. Support MFA. Rotate session ids at login, expire sessions, invalidate on logout. Reset flows use single-use, short-lived tokens.

## Cryptography
Do not invent algorithms. Use AES-GCM or ChaCha20-Poly1305 for encryption, and a library-managed key. Generate randomness with a cryptographic source. Compare secrets in constant time.

## Request forgery and redirects
Protect state-changing requests with SameSite cookies and anti-CSRF tokens. For server-side fetches of user URLs, allowlist hosts and block internal address ranges. Validate redirect targets against an allowlist.

## File handling
Never use user input directly in paths. Generate storage names. Check type by content, limit size, store outside the web root, scan if needed.

## Deserialization
Do not deserialize untrusted data with formats that can run code (for example pickle). Use plain data formats and validate their schema.

## Logging
Log who did what and when. Never log passwords, tokens, or full card numbers. Neutralize newlines in logged user input.

## Dependencies and build
Lock versions, verify integrity, review new packages, update regularly, and keep CI credentials least privileged.
