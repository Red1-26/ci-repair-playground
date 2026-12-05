from decimal import Decimal

from invoicer.money import format_money, to_cents


def test_to_cents_rounds_halves_up() -> None:
    assert to_cents(Decimal("2.345")) == Decimal("2.35")
    assert to_cents(Decimal("2.344")) == Decimal("2.34")


def test_format_money_shows_two_decimals_and_a_thousands_separator() -> None:
    assert format_money(Decimal("1234.5")) == "1,234.50 EUR"
    assert format_money(Decimal("0.1"), "USD") == "0.10 USD"
