from decimal import Decimal

import pytest

from invoicer.catalog import codes, find_product, line_for


def test_find_product_ignores_case_and_spaces() -> None:
    product = find_product("  pen ")
    assert product is not None
    assert product.name == "Ballpoint pen"


def test_find_product_returns_none_for_an_unknown_code() -> None:
    assert find_product("NOPE") is None


def test_line_for_uses_the_catalog_price() -> None:
    assert line_for("ink", 2).amount == Decimal("25.80")


def test_line_for_an_unknown_code_raises_key_error() -> None:
    with pytest.raises(KeyError):
        line_for("NOPE")


def test_codes_are_sorted() -> None:
    assert codes() == ["INK", "NB-A5", "PEN"]
