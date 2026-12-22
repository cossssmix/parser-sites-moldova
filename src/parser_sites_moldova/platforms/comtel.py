"""Comtel.md scraper."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..browser.http import HttpClient
from ..models import Product, SearchQuery
from ..utils.price import parse_price
from .base import BaseScraper


class ComtelScraper(BaseScraper):
    def catalog_url(self) -> str:
        return f"{str(self.shop.url).rstrip('/')}/catalog/laptopuri"

    async def search(self, query: SearchQuery) -> list[Product]:
        async with HttpClient() as client:
            resp = await client.get(self.catalog_url())
        return self.parse_search(resp.text, query)

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select(".product-card"):
            link_el = card.select_one("a[href]")
            href = link_el.get("href") if link_el else None
            if not href:
                continue
            url = urljoin(str(self.shop.url), str(href))
            name_el = card.select_one("h3")
            name = name_el.get_text(strip=True) if name_el else ""
            if query.query and "laptop" not in query.query.lower() and query.query.lower() not in name.lower():
                continue
            import re

            price_text = "0"
            m = re.search(r"([\d\s]+)\s*<[^>]*>\s*MDL\s*</", str(card))
            if m:
                price_text = m.group(1)
            price = parse_price(price_text)
            img = card.select_one("img")
            img_src = img.get("src") if img else None
            img_url = urljoin(str(self.shop.url), str(img_src)) if img_src else None
            out.append(
                Product(
                    id=f"comtel:{href}",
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

    async def fetch_product(self, url: str) -> Product | None:
        return None

    async def close(self) -> None:
        return None