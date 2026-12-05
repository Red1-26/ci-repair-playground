"""Invoices: lines, an optional discount and VAT."""

from dataclasses import dataclass
from decimal import Decimal

from invoicer.money import to_cents


@dataclass(frozen=True)
class Line:
    """One invoice line: what was sold, its unit price and how many."""

    description: str
    unit_price: Decimal
    quantity: int = 1

    def __post_init__(self) -> None:
        if self.unit_price < 0:
            raise ValueError("a unit price cannot be negative")
        if self.quantity < 1:
            raise ValueError("a line needs a quantity of at least 1")

    @property
    def amount(self) -> Decimal:
        return self.unit_price * self.quantity


@dataclass(frozen=True)
class Invoice:
    """Lines, a discount in percent of the subtotal, and VAT charged on the discounted amount."""

    lines: tuple[Line, ...]
    vat_rate: Decimal = Decimal("0.20")
    discount_percent: Decimal = Decimal(0)

    def __post_init__(self) -> None:
        if not 0 <= self.discount_percent <= 100:
            raise ValueError("a discount is between 0 and 100 percent")
        if self.vat_rate < 0:
            raise ValueError("a VAT rate cannot be negative")

    def subtotal(self) -> Decimal:
        """The sum of the lines, before discount and VAT."""
        return to_cents(sum((line.amount for line in self.lines), Decimal(0)))

    def discount(self) -> Decimal:
        return to_cents(self.subtotal() * self.discount_percent / 100)

    def vat(self) -> Decimal:
        """VAT on the subtotal minus the discount."""
        return to_cents((self.subtotal() - self.discount()) * self.vat_rate)

    def total(self) -> Decimal:
        return self.subtotal() - self.discount() + self.vat()
