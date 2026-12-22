"""OpenCart-based shop scraper (NeoComputer, Accent, Unicom)."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import quote_plus, urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..models import Product, SearchQuery
from ..utils.price import parse_price
from .base import PlatformScraper


class OpenCartScraper(PlatformScraper):
    def search_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return f"{base}/index.php?route=product/search&search={quote_plus(query.query)}"

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for wrap in soup.select(".product-wrap, .product-layout, .product-thumb"):
            link = wrap.select_one(".image a, a[href]")
            if not link:
                parent = wrap.find_parent("a")
                link = parent
            if not link:
                continue
            href = link.get("href")
            if not href:
                continue
            url = urljoin(str(self.shop.url), str(href))
            img = wrap.select_one("img")
            name = None
            name_el = wrap.select_one(".caption h4 a, .name a, h4 a")
            if name_el:
                name = name_el.get_text(strip=True)
            if not name and img:
                alt = img.get("alt")
                title = img.get("title")
                name = str(alt) if alt is not None else (str(title) if title is not None else None)
            name = (name or "").strip()
            price_el = wrap.select_one(".price-current, .price-new, .price")
            price_text = price_el.get_text(strip=True) if price_el else "0"
            price = parse_price(price_text)
            out.append(
                Product(
                    id=f"{self.shop.id}:{href}",
                    shop_id=self.shop.id,
                    name=name or "product",
                    url=HttpUrl(url),
                    price=Decimal(price),
                    currency="MDL",
                    image_url=HttpUrl(str(img.get("src"))) if img and img.get("src") else None,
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