"""Money: amounts are exact decimals, rounded half up to the cent."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def to_cents(amount: Decimal) -> Decimal:
    """Round an amount to the cent, halves away from zero, as invoices do."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def format_money(amount: Decimal, currency: str = "EUR") -> str:
    """Format an amount with two decimals, a thousands separator and its currency code."""
    return f"{to_cents(amount):,.2f} {currency}"
