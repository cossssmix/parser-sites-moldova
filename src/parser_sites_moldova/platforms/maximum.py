"""Maximum.md scraper."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..models import Product, SearchQuery
from .base import PlatformScraper


class MaximumScraper(PlatformScraper):
    def search_url(self, query: SearchQuery) -> str:
        from urllib.parse import quote_plus

        return f"https://maximum.md/ro/search?query={quote_plus(query.query)}"

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select("div.js-content.product__item"):
            title_el = card.select_one(".product__item__title a")
            if not title_el:
                continue
            name = title_el.get_text(strip=True)
            href = title_el.get("href", "")
            url = urljoin("https://maximum.md", str(href))
            price_el = card.select_one(".product__item__price-current")
            price_text = price_el.get_text(strip=True) if price_el else "0"
            price = "".join(ch for ch in price_text if ch.isdigit() or ch in ".,")
            price = price.replace(",", ".") or "0"
            img_el = card.select_one("img.lazy-load")
            img = img_el.get("data-src") if img_el else None
            out.append(
                Product(
                    id=f"maximum:{href}",
                    shop_id=self.shop.id,
                    name=name,
                    url=HttpUrl(url),
                    price=Decimal(price),
                    currency="MDL",
                    image_url=HttpUrl(str(img)) if img else None,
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