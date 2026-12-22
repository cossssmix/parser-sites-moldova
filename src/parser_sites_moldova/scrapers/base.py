"""Base scraper contract."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Self

from ..models import Product, SearchQuery, Shop


class BaseScraper(ABC):
    """Abstract base for all shop scrapers."""

    shop: Shop

    def __init__(self, shop: Shop, *, proxy: str | None = None) -> None:
        self.shop = shop
        self.proxy = proxy

    @abstractmethod
    async def search(self, query: SearchQuery) -> list[Product]:
        """Search products matching the query."""

    @abstractmethod
    async def fetch_product(self, url: str) -> Product | None:
        """Fetch a single product page."""

    async def close(self) -> None:
        return None

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()