"""Scraper registry: shop_id -> scraper class."""

from __future__ import annotations

from ..config import SHOP_BY_ID
from ..models import Shop
from ..platforms.generic import GenericScraper
from ..platforms.maximum import MaximumScraper
from ..platforms.ultra import UltraScraper
from .base import BaseScraper

REGISTRY: dict[str, type[BaseScraper]] = {}

# Dedicated scrapers
REGISTRY["ultra"] = UltraScraper
REGISTRY["maximum"] = MaximumScraper


def register(shop_id: str, cls: type[BaseScraper]) -> None:
    REGISTRY[shop_id] = cls


def get_scraper(shop_id: str, *, proxy: str | None = None) -> BaseScraper:
    shop: Shop = SHOP_BY_ID[shop_id]
    cls = REGISTRY.get(shop_id, GenericScraper)
    return cls(shop, proxy=proxy)


def all_scrapers(*, proxy: str | None = None) -> list[BaseScraper]:
    return [get_scraper(s.id, proxy=proxy) for s in SHOP_BY_ID.values()]