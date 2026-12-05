from decimal import Decimal

import pytest

from invoicer.invoice import Invoice, Line


def make_invoice(discount_percent: str = "0") -> Invoice:
    return Invoice(
        lines=(
            Line("Ballpoint pen", Decimal("1.20"), 10),
            Line("A5 notebook", Decimal("3.50"), 2),
        ),
        vat_rate=Decimal("0.20"),
        discount_percent=Decimal(discount_percent),
    )


def test_subtotal_adds_every_line() -> None:
    assert make_invoice().subtotal() == Decimal("19.00")


def test_discount_is_a_percent_of_the_subtotal() -> None:
    assert make_invoice("10").discount() == Decimal("1.90")


def test_vat_applies_after_the_discount() -> None:
    assert make_invoice("10").vat() == Decimal("3.42")


def test_total_is_the_discounted_subtotal_plus_vat() -> None:
    assert make_invoice("10").total() == Decimal("20.52")


def test_a_line_needs_a_quantity_of_at_least_one() -> None:
    with pytest.raises(ValueError):
        Line("Nothing", Decimal("1.00"), 0)


def test_a_discount_above_100_percent_is_refused() -> None:
    with pytest.raises(ValueError):
        Invoice(lines=(), discount_percent=Decimal("150"))
