"""Horoshop-based shop scraper (DoxyTerra)."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import quote_plus, urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..models import Product, SearchQuery
from ..utils.price import parse_price
from .base import PlatformScraper


class HoroshopScraper(PlatformScraper):
    def search_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return f"{base}/?s={quote_plus(query.query)}"

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select(".catalogCard-box"):
            link = card.select_one(".catalogCard-image")
            href = link.get("href") if link else None
            if not href:
                continue
            url = urljoin(str(self.shop.url), str(href))
            img = card.select_one("img")
            name = None
            if link:
                name = link.get("aria-label")
            if not name and img:
                name = img.get("alt") or img.get("title")
            name = (str(name) if name is not None else "").strip()
            price_el = card.select_one(".catalogCard-price")
            price_text = price_el.get_text(strip=True) if price_el else "0"
            price = parse_price(price_text)
            img_src = img.get("src") if img else None
            img_url = urljoin(str(self.shop.url), str(img_src)) if img_src else None
            out.append(
                Product(
                    id=f"{self.shop.id}:{href}",
                    shop_id=self.shop.id,
                    name=name or "product",
                    url=HttpUrl(url),
                    price=Decimal(price),
                    currency="MDL",
                    image_url=HttpUrl(img_url) if img_url else None,
                )
            )
            if len(out) >= query.limit:
                break
        return out

    async def search(self, query: SearchQuery) -> list[Product]:
        html = await self._fetch_html(self.search_url(query))
        return self.parse_search(html, query)

    async def fetch_product(self, url: str) -> Product | None:
        return None