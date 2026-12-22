"""WooCommerce-based shop scraper (Netshop, Megashop)."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import quote_plus, urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..models import Product, SearchQuery
from ..utils.price import parse_price
from .base import PlatformScraper


class WooCommerceScraper(PlatformScraper):
    def search_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return f"{base}/?s={quote_plus(query.query)}&post_type=product"

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select(".product-grid-item, li.product"):
            link = card.select_one("h3 a, h2 a, .wd-entities-title a, a.woocommerce-LoopProduct-link")
            if not link:
                link = card.select_one("a[href]")
            if not link:
                continue
            href = link.get("href")
            if not href:
                continue
            url = urljoin(str(self.shop.url), str(href))
            name = link.get_text(strip=True)
            price_el = card.select_one(".price ins .woocommerce-Price-amount, .price .woocommerce-Price-amount")
            price_text = price_el.get_text(strip=True) if price_el else "0"
            price = parse_price(price_text)
            img = card.select_one("img")
            img_src = img.get("src") if img else None
            out.append(
                Product(
                    id=f"{self.shop.id}:{href}",
                    shop_id=self.shop.id,
                    name=name or "product",
                    url=HttpUrl(url),
                    price=Decimal(price),
                    currency="MDL",
                    image_url=HttpUrl(str(img_src)) if img_src else None,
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