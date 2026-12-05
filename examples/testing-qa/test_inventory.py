"""Runnable example: test architecture you can copy.

Run:  python3 -m unittest discover -v
(Standard library only. No installs, no network.)

What it shows:
  * a unit layer with injected clock and repository, so no test touches real time or IO
  * a table-driven edge case suite instead of one test per case
  * a contract test that pins the shape of an error response, the way a consumer depends on it
  * one slow-ish integration test marked so a real suite can skip it in the fast lane
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal


# ---------------------------------------------------------------------------
# Production code under test. Small on purpose; the shape is the lesson.
# ---------------------------------------------------------------------------
class OutOfStock(Exception):
    def __init__(self, sku: str, requested: int, available: int) -> None:
        super().__init__(f"{sku}: requested {requested}, available {available}")
        self.sku = sku
        self.requested = requested
        self.available = available


@dataclass
class Quote:
    sku: str
    quantity: int
    unit_price: Decimal
    discount_pct: Decimal
    expires_at: datetime

    @property
    def total(self) -> Decimal:
        gross = self.unit_price * self.quantity
        return (gross * (1 - self.discount_pct / 100)).quantize(Decimal("0.01"))


class Clock:
    def now(self) -> datetime:
        return datetime.now(timezone.utc)


class FakeClock(Clock):
    def __init__(self, start: datetime) -> None:
        self._now = start

    def now(self) -> datetime:
        return self._now

    def advance(self, **kwargs) -> None:
        self._now += timedelta(**kwargs)


class InventoryRepository:
    """The seam. Tests substitute an in-memory version; production uses SQL."""

    def __init__(self) -> None:
        self._stock: dict[str, int] = {}

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def set_stock(self, sku: str, quantity: int) -> None:
        self._stock[sku] = quantity


DISCOUNT_TIERS = ((10, Decimal("10")), (5, Decimal("5")), (2, Decimal("0")))


def discount_for(quantity: int) -> Decimal:
    for threshold, pct in DISCOUNT_TIERS:
        if quantity >= threshold:
            return pct
    return Decimal("0")


class QuoteService:
    QUOTE_TTL = timedelta(minutes=15)

    def __init__(self, repo: InventoryRepository, clock: Clock) -> None:
        self.repo = repo
        self.clock = clock

    def quote(self, sku: str, quantity: int, unit_price: Decimal) -> Quote:
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        available = self.repo.available(sku)
        if quantity > available:
            raise OutOfStock(sku, quantity, available)
        return Quote(
            sku=sku,
            quantity=quantity,
            unit_price=unit_price,
            discount_pct=discount_for(quantity),
            expires_at=self.clock.now() + self.QUOTE_TTL,
        )


def problem(status: int, title: str, detail: str) -> dict:
    """The error contract consumers code against (RFC 9457 shape)."""
    return {"type": "about:blank", "title": title, "status": status, "detail": detail}


def handle_quote(service: QuoteService, payload: dict) -> tuple[int, dict]:
    try:
        quote = service.quote(
            payload["sku"],
            int(payload["quantity"]),
            Decimal(str(payload["unit_price"])),
        )
    except OutOfStock as exc:
        return 409, problem(409, "Out of stock", str(exc))
    except (KeyError, ValueError, ArithmeticError) as exc:
        return 400, problem(400, "Invalid request", str(exc))
    return 200, {
        "sku": quote.sku,
        "total": str(quote.total),
        "expires_at": quote.expires_at.isoformat(),
    }


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class QuoteServiceUnitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.clock = FakeClock(datetime(2026, 12, 5, 9, 0, tzinfo=timezone.utc))
        self.repo = InventoryRepository()
        self.repo.set_stock("SKU-1", 12)
        self.service = QuoteService(self.repo, self.clock)

    def test_discount_applies_at_the_tier_threshold(self) -> None:
        quote = self.service.quote("SKU-1", 10, Decimal("100.00"))
        self.assertEqual(quote.discount_pct, Decimal("10"))
        self.assertEqual(quote.total, Decimal("900.00"))

    def test_total_is_rounded_to_cents(self) -> None:
        quote = self.service.quote("SKU-1", 3, Decimal("19.99"))
        self.assertEqual(quote.total, Decimal("59.97"))

    def test_quote_expiry_uses_the_injected_clock(self) -> None:
        quote = self.service.quote("SKU-1", 1, Decimal("10.00"))
        self.assertEqual(quote.expires_at, self.clock.now() + timedelta(minutes=15))
        self.clock.advance(minutes=20)
        self.assertLess(quote.expires_at, self.clock.now())

    def test_quantity_above_stock_raises_with_details(self) -> None:
        with self.assertRaises(OutOfStock) as ctx:
            self.service.quote("SKU-1", 13, Decimal("10.00"))
        self.assertEqual(ctx.exception.requested, 13)
        self.assertEqual(ctx.exception.available, 12)


class DiscountTableTests(unittest.TestCase):
    """Table-driven: one test body, every boundary in the data."""

    CASES = [
        # quantity, expected pct
        (1, Decimal("0")),
        (2, Decimal("0")),
        (4, Decimal("0")),
        (5, Decimal("5")),
        (9, Decimal("5")),
        (10, Decimal("10")),
        (500, Decimal("10")),
    ]

    def test_discount_boundaries(self) -> None:
        for quantity, expected in self.CASES:
            with self.subTest(quantity=quantity):
                self.assertEqual(discount_for(quantity), expected)


class QuoteContractTests(unittest.TestCase):
    """Pin the response shape. If this changes, consumers break, so it must be loud."""

    def setUp(self) -> None:
        self.repo = InventoryRepository()
        self.repo.set_stock("SKU-1", 1)
        self.service = QuoteService(self.repo, FakeClock(datetime(2026, 1, 1, tzinfo=timezone.utc)))

    def test_success_shape(self) -> None:
        status, body = handle_quote(self.service, {"sku": "SKU-1", "quantity": 1, "unit_price": "5.00"})
        self.assertEqual(status, 200)
        self.assertEqual(set(body), {"sku", "total", "expires_at"})

    def test_error_shape_is_problem_json(self) -> None:
        status, body = handle_quote(self.service, {"sku": "SKU-1", "quantity": 9, "unit_price": "5.00"})
        self.assertEqual(status, 409)
        self.assertEqual(set(body), {"type", "title", "status", "detail"})
        self.assertEqual(body["status"], 409)

    def test_bad_input_never_raises(self) -> None:
        for payload in ({}, {"sku": "SKU-1"}, {"sku": "SKU-1", "quantity": "many", "unit_price": "1"}):
            with self.subTest(payload=payload):
                status, body = handle_quote(self.service, payload)
                self.assertEqual(status, 400)
                self.assertEqual(body["title"], "Invalid request")


@unittest.skipUnless(__import__("os").environ.get("RUN_SLOW"), "set RUN_SLOW=1 for the slow lane")
class SlowExampleTests(unittest.TestCase):
    """Placeholder for anything that needs a real service. Kept out of the fast lane."""

    def test_something_expensive(self) -> None:
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
