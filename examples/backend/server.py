#!/usr/bin/env python3
"""A small reference API that shows the decisions, not a framework.

Run:  python3 server.py --port 8000
Try:  curl -i localhost:8000/v1/orders -H 'X-Api-Key: demo'

What it demonstrates, all with the Python standard library:
  * RFC 9457 problem+json errors, including field-level validation errors
  * keyset (cursor) pagination that stays stable while rows are inserted
  * idempotent POST with Idempotency-Key replay
  * optimistic concurrency with ETag / If-Match and 412 / 428
  * rate limiting with RateLimit-Policy / RateLimit headers and 429 + Retry-After
  * deprecation signalling with RFC 9745 Deprecation and RFC 8594 Sunset
"""
from __future__ import annotations

import argparse
import base64
import json
import re
import threading
import time
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PROBLEM_JSON = "application/problem+json"
RATE_LIMIT = 30           # requests per window, per API key
RATE_WINDOW = 60.0        # seconds


# --------------------------------------------------------------------------
# Problems (RFC 9457). One helper, so every error has the same shape.
# --------------------------------------------------------------------------
def problem(status: int, title: str, detail: str, *, type_: str = "about:blank",
            instance: str | None = None, **extra) -> tuple[int, dict, dict]:
    body = {"type": type_, "title": title, "status": status, "detail": detail}
    if instance:
        body["instance"] = instance
    body.update(extra)
    return status, body, {"Content-Type": PROBLEM_JSON}


# --------------------------------------------------------------------------
# Storage. A dict is enough to show the contract; a database changes nothing
# about the HTTP surface above it.
# --------------------------------------------------------------------------
class Store:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._rows: dict[str, dict] = {}
        self._seq = 0
        self._idempotency: dict[str, tuple[int, dict]] = {}

    def create(self, *, customer: str, amount_cents: int, currency: str) -> dict:
        with self._lock:
            self._seq += 1
            row = {
                "id": f"ord_{self._seq:06d}",
                # A sortable timestamp plus the id is the whole point of keyset paging.
                "created_at": datetime.now(timezone.utc).isoformat(timespec="microseconds"),
                "customer": customer,
                "amount_cents": amount_cents,
                "currency": currency,
                "rev": 1,
            }
            self._rows[row["id"]] = row
            return dict(row)

    def get(self, order_id: str) -> dict | None:
        with self._lock:
            row = self._rows.get(order_id)
            return dict(row) if row else None

    def update(self, order_id: str, expected_rev: int, **changes) -> dict | None:
        with self._lock:
            row = self._rows.get(order_id)
            if row is None or row["rev"] != expected_rev:
                return None
            row.update(changes)
            row["rev"] += 1
            return dict(row)

    def page(self, limit: int, cursor: str | None) -> tuple[list[dict], str | None]:
        with self._lock:
            rows = sorted(self._rows.values(), key=lambda r: (r["created_at"], r["id"]))
        if cursor:
            after = decode_cursor(cursor)
            rows = [r for r in rows if (r["created_at"], r["id"]) > after]
        chunk = rows[:limit]
        next_cursor = encode_cursor(chunk[-1]) if len(rows) > limit else None
        return chunk, next_cursor

    def replay(self, key: str) -> tuple[int, dict] | None:
        with self._lock:
            return self._idempotency.get(key)

    def remember(self, key: str, status: int, body: dict) -> None:
        with self._lock:
            self._idempotency[key] = (status, body)


def encode_cursor(row: dict) -> str:
    raw = f'{row["created_at"]}|{row["id"]}'.encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def decode_cursor(cursor: str) -> tuple[str, str]:
    padded = cursor + "=" * (-len(cursor) % 4)
    created_at, order_id = base64.urlsafe_b64decode(padded).decode().split("|", 1)
    return created_at, order_id


class RateLimiter:
    """Token bucket per API key, refilled continuously."""

    def __init__(self, limit: int, window: float) -> None:
        self.limit = limit
        self.window = window
        self._buckets: dict[str, tuple[float, float]] = {}
        self._lock = threading.Lock()

    def check(self, key: str) -> tuple[bool, int, int]:
        now = time.monotonic()
        rate = self.limit / self.window
        with self._lock:
            tokens, last = self._buckets.get(key, (float(self.limit), now))
            tokens = min(float(self.limit), tokens + (now - last) * rate)
            allowed = tokens >= 1
            if allowed:
                tokens -= 1
            self._buckets[key] = (tokens, now)
            remaining = int(tokens)
            reset = int((self.limit - tokens) / rate) if tokens < self.limit else 0
        return allowed, remaining, reset


STORE = Store()
LIMITER = RateLimiter(RATE_LIMIT, RATE_WINDOW)
ORDER_PATH = re.compile(r"^/v1/orders/(?P<id>ord_\d+)$")
VALIDATION = {
    "customer": lambda v: isinstance(v, str) and 1 <= len(v) <= 120,
    "amount_cents": lambda v: isinstance(v, int) and 1 <= v <= 100_000_000,
    "currency": lambda v: isinstance(v, str) and bool(re.fullmatch(r"[A-Z]{3}", v or "")),
}


def validate(payload: dict) -> list[dict]:
    errors = []
    for field, ok in VALIDATION.items():
        if field not in payload:
            errors.append({"pointer": f"/{field}", "code": "missing", "detail": "Required."})
        elif not ok(payload[field]):
            errors.append({"pointer": f"/{field}", "code": "invalid", "detail": f"Invalid {field}."})
    return errors


class Handler(BaseHTTPRequestHandler):
    server_version = "reference-api/1.0"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args) -> None:
        print(f"{self.address_string()} {fmt % args}")

    def emit(self, status: int, body: dict, headers: dict) -> None:
        payload = json.dumps(body, indent=2).encode()
        headers = dict(headers)
        self.send_response(status)
        self.send_header("Content-Type", headers.pop("Content-Type", "application/json"))
        self.send_header("Content-Length", str(len(payload)))
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(payload)

    def send_json(self, status: int, body: dict, headers: dict | None = None) -> None:
        self.emit(status, body, headers or {})

    def read_json(self) -> dict | None:
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > 1_000_000:
            return None
        try:
            return json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            return None

    def guard(self) -> bool:
        """Rate limit the request before it reaches any handler."""
        key = self.headers.get("X-Api-Key") or "anonymous"
        allowed, remaining, reset = LIMITER.check(key)
        self.rate_headers = {
            "RateLimit-Policy": f'"default";q={RATE_LIMIT};w={RATE_WINDOW:g}',
            "RateLimit": f'"default";r={remaining};t={reset}',
        }
        if allowed:
            return True
        status, body, headers = problem(
            429, "Too many requests",
            f"Limit is {RATE_LIMIT} requests per {RATE_WINDOW:g} seconds for this key.",
            type_="https://example.com/problems/rate-limited",
        )
        headers.update(self.rate_headers)
        headers["Retry-After"] = str(max(reset, 1))
        self.emit(status, body, headers)
        return False

    # ---- routing --------------------------------------------------------
    def do_GET(self) -> None:
        if not self.guard():
            return
        url = urlparse(self.path)
        if url.path == "/v1/orders":
            query = parse_qs(url.query)
            try:
                limit = min(max(int(query.get("limit", ["20"])[0]), 1), 100)
            except ValueError:
                return self.emit(*problem(400, "Invalid limit", "limit must be an integer."))
            cursor = query.get("cursor", [None])[0]
            rows, next_cursor = STORE.page(limit, cursor)
            body = {"data": rows}
            if next_cursor:
                body["next_cursor"] = next_cursor
            return self.send_json(200, body, self.rate_headers)

        if url.path == "/v1/legacy-orders":
            # Deprecated: RFC 9745 Deprecation (structured date), RFC 8594 Sunset.
            sunset = (datetime.now(timezone.utc) + timedelta(days=90)).strftime(
                "%a, %d %b %Y %H:%M:%S GMT")
            headers = {
                "Deprecation": f"@{int(time.time())}",
                "Sunset": sunset,
                "Link": ('</v1/orders>; rel="successor-version", '
                         '</docs/migrate>; rel="deprecation"; type="text/html"'),
            }
            return self.send_json(200, {"data": []}, headers)

        match = ORDER_PATH.match(url.path)
        if match:
            row = STORE.get(match.group("id"))
            if row is None:
                return self.emit(*problem(404, "Order not found",
                                          f"No order with id {match.group('id')}.",
                                          instance=url.path))
            etag = f'W/"{row["id"]}-{row["rev"]}"'
            if self.headers.get("If-None-Match") == etag:
                self.send_response(304)
                self.send_header("ETag", etag)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            return self.send_json(200, row, {"ETag": etag, "Cache-Control": "no-cache"})

        return self.emit(*problem(404, "Not found", f"No route for {url.path}.", instance=url.path))

    def do_POST(self) -> None:
        if not self.guard():
            return
        url = urlparse(self.path)
        if url.path != "/v1/orders":
            return self.emit(*problem(404, "Not found", f"No route for {url.path}.", instance=url.path))

        key = self.headers.get("Idempotency-Key")
        if not key:
            return self.emit(*problem(
                400, "Idempotency-Key required",
                "Send an Idempotency-Key header so a retry cannot create a duplicate order."))

        replay = STORE.replay(key)
        if replay is not None:
            status, body = replay
            return self.send_json(status, body, {"Idempotent-Replayed": "true"})

        payload = self.read_json()
        if payload is None:
            return self.emit(*problem(400, "Malformed body", "Body must be a JSON object."))

        errors = validate(payload)
        if errors:
            return self.emit(*problem(
                422, "Validation failed", "One or more fields are invalid.",
                type_="https://example.com/problems/validation",
                errors=errors))

        row = STORE.create(
            customer=payload["customer"],
            amount_cents=payload["amount_cents"],
            currency=payload["currency"],
        )
        STORE.remember(key, 201, row)
        return self.send_json(201, row, {
            "Location": f'/v1/orders/{row["id"]}',
            "ETag": f'W/"{row["id"]}-{row["rev"]}"',
        })

    def do_PATCH(self) -> None:
        if not self.guard():
            return
        url = urlparse(self.path)
        match = ORDER_PATH.match(url.path)
        if not match:
            return self.emit(*problem(404, "Not found", f"No route for {url.path}.", instance=url.path))

        # Look the row up first: a missing resource is 404 whatever the headers say.
        row = STORE.get(match.group("id"))
        if row is None:
            return self.emit(*problem(404, "Order not found", f"No order with id {match.group('id')}."))

        if_match = self.headers.get("If-Match")
        if not if_match:
            return self.emit(*problem(
                428, "Precondition required",
                "Send If-Match with the ETag you last read, so concurrent edits cannot overwrite each other."))
        current = f'W/"{row["id"]}-{row["rev"]}"'
        if if_match != current:
            return self.emit(*problem(
                412, "Precondition failed",
                "The order changed since you read it. Re-read it and retry.",
                current_etag=current))

        payload = self.read_json() or {}
        changes = {k: v for k, v in payload.items() if k in {"customer", "amount_cents", "currency"}}
        updated = STORE.update(match.group("id"), row["rev"], **changes)
        if updated is None:
            return self.emit(*problem(412, "Precondition failed", "The order changed. Re-read and retry."))
        return self.send_json(200, updated, {"ETag": f'W/"{updated["id"]}-{updated["rev"]}"'})

    def do_DELETE(self) -> None:
        return self.emit(*problem(405, "Method not allowed", "Orders cannot be deleted; cancel instead."))


def main() -> None:
    parser = argparse.ArgumentParser(description="Reference API for the backend skill.")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"listening on http://127.0.0.1:{args.port}  (send X-Api-Key: demo)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    main()
