"""A small product catalog, and invoice lines built from it."""

from collections.abc import Iterator
from dataclasses import dataclass
from decimal import Decimal

from invoicer.invoice import Line


@dataclass(frozen=True)
class Product:
    code: str
    name: str
    unit_price: Decimal


CATALOG: dict[str, Product] = {
    product.code: product
    for product in (
        Product("PEN", "Ballpoint pen", Decimal("1.20")),
        Product("NB-A5", "A5 notebook", Decimal("3.50")),
        Product("INK", "Ink cartridge", Decimal("12.90")),
    )
}


def codes() -> list[str]:
    """The catalog's product codes, sorted."""
    return sorted(CATALOG)


def find_product(code: str) -> Product | None:
    """The product with this code, or None. Codes ignore case and surrounding spaces."""
    return CATALOG.get(code.strip().upper())


def line_for(code: str, quantity: int = 1) -> Line:
    """An invoice line for a catalog product; an unknown code raises KeyError."""
    product = find_product(code)
    if product is None:
        raise KeyError(f"unknown product code: {code!r}")
    return Line(product.name, product.unit_price, quantity)
