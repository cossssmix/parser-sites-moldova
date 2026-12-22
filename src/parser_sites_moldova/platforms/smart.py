"""Smart.md scraper."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import quote_plus, urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..models import Product, SearchQuery
from .base import PlatformScraper


class SmartScraper(PlatformScraper):
    def search_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return f"{base}/search?search={quote_plus(query.query)}"

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select(".custom_product_container"):
            link = card.select_one(".custom_product_image a")
            if not link:
                continue
            href = link.get("href")
            if not href:
                continue
            url = urljoin(str(self.shop.url), str(href))
            img = card.select_one(".custom_product_image img")
            name = img.get("alt") if img else None
            name = str(name).strip() if name is not None else ""
            wish = card.select_one(".button-wishlist")
            price_raw = wish.get("data-price") if wish else None
            price = str(price_raw) if price_raw is not None else "0"
            out.append(
                Product(
                    id=f"{self.shop.id}:{href}",
                    shop_id=self.shop.id,
                    name=name or "product",
                    url=HttpUrl(url),
                    price=Decimal(price),
                    currency="MDL",
                    image_url=HttpUrl(urljoin(str(self.shop.url), str(img.get("src")))) if img and img.get("src") else None,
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