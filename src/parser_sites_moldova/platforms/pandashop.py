"""PandaShop.md scraper (Cloudflare-protected)."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import quote_plus, urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..browser.factory import open_nodriver
from ..models import Product, SearchQuery
from ..utils.price import parse_price
from .base import BaseScraper


class PandaShopScraper(BaseScraper):
    def search_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return f"{base}/ru/search/?text={quote_plus(query.query)}"

    async def search(self, query: SearchQuery) -> list[Product]:
        browser = await open_nodriver(headless=True)
        try:
            page = await browser.get(self.search_url(query))
            await page.sleep(10)
            html = await page.get_content()
        finally:
            await browser.stop()
        return self.parse_search(html, query)

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select(".card-inner"):
            name_meta = card.select_one('meta[itemprop="name"]')
            name = name_meta.get("content") if name_meta else None
            name = str(name).strip() if name is not None else ""
            link_el = card.select_one('a[href*="/product/"]')
            href = link_el.get("href") if link_el else None
            if not href:
                continue
            url = urljoin(str(self.shop.url), str(href))
            price_el = card.select_one(".card-price_curr")
            price = parse_price(price_el.get_text(strip=True) if price_el else "0")
            img_meta = card.select_one('meta[itemprop="image"]')
            img_src = img_meta.get("content") if img_meta else None
            img_url = urljoin(str(self.shop.url), str(img_src)) if img_src else None
            out.append(
                Product(
                    id=f"pandashop:{href}",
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