"""Ranking helpers for choosing best price/spec value (laptops)."""

from __future__ import annotations

from ..models import Product


def _spec_int(specs: dict, *keys: str) -> int:
    for k in keys:
        for key, val in specs.items():
            if k in key.lower():
                try:
                    return int(str(val).split()[0])
                except (ValueError, IndexError):
                    continue
    return 0


def value_score(product: Product) -> float:
    """Higher is better. Price per unit of (RAM*storage) inverted."""
    ram = _spec_int(product.specs, "ram", "memory")
    storage = _spec_int(product.specs, "ssd", "storage", "hdd")
    denom = max(ram * storage, 1)
    return denom / float(product.price) if product.price else 0.0


def sort_by_value(products: list[Product]) -> list[Product]:
    return sorted(products, key=value_score, reverse=True)