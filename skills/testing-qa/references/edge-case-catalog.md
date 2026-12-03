# Edge case catalog

## Numbers
0, 1, -1, maximum and minimum integer, overflow, NaN, floating point rounding (0.1 + 0.2), division by zero, very large decimals, locale separators.

## Strings
Empty, whitespace only, very long, leading and trailing spaces, unicode (accents, emoji, right-to-left text), mixed normalization forms, newline and tab characters, quotes, SQL and HTML metacharacters, null bytes.

## Collections
Empty, one item, many items, duplicates, unsorted, nested, null elements, very large size, concurrent modification.

## Dates and time
Midnight, end of month, leap day, DST changes, different time zones, far past and far future, clock going backward, expiry exactly at the boundary.

## Files and I/O
Missing file, empty file, huge file, wrong encoding, no permission, disk full, path with spaces or unicode, partial write, slow or dropped connection.

## Network and services
Timeout, 5xx, malformed response, slow response, duplicate delivery, out-of-order events, rate limiting, retries causing duplicates.

## Users and state
Not logged in, expired session, wrong role, two tabs, double click, back button, refresh mid-action, interrupted flow, first-time user with no data.

## Concurrency
Two writers on one record, check-then-act races, deadlock, shared mutable state, retry storms.
