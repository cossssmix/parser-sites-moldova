"""Generic scraper usable by all shops until a dedicated parser is written.

Each shop may override ``search_url`` / ``parse_search``. The default
implementation builds a best-effort search URL and returns an empty list
so the pipeline never crashes on an unimplemented shop.
"""

from __future__ import annotations

from urllib.parse import quote_plus

from bs4 import BeautifulSoup

from ..models import Product, SearchQuery
from .base import PlatformScraper


class GenericScraper(PlatformScraper):
    SEARCH_PATH = "/search?q={q}"

    def search_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return base + self.SEARCH_PATH.format(q=quote_plus(query.query))

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        # Shops override this. Default: no products parsed.
        return []

    async def search(self, query: SearchQuery) -> list[Product]:
        html = await self._fetch_html(self.search_url(query))
        return self.parse_search(html, query)

    async def fetch_product(self, url: str) -> Product | None:
        html = await self._fetch_html(url)
        # Minimal: return None until dedicated parser exists.
        _ = BeautifulSoup(html, "lxml")
        return None