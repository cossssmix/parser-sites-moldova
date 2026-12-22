"""Bomba.md scraper (Cloudflare-protected)."""

from __future__ import annotations

from decimal import Decimal
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..browser.factory import open_nodriver
from ..models import Product, SearchQuery
from ..utils.price import parse_price
from .base import BaseScraper


class BombaScraper(BaseScraper):
    async def search(self, query: SearchQuery) -> list[Product]:
        browser = await open_nodriver(headless=True)
        try:
            page = await browser.get(str(self.shop.url))
            await page.sleep(15)
            inputs = await page.query_selector_all('input[name="query"]')
            if inputs:
                await inputs[0].clear_input()
                await inputs[0].send_keys(query.query)
                await inputs[0].send_keys("\n")
            await page.sleep(12)
            html = await page.get_content()
        finally:
            await browser.stop()
        return self.parse_search(html, query)

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for card in soup.select(".card-product-item"):
            link = None
            for a in card.select("a[href]"):
                href = a.get("href")
                if href and "/product/" in str(href):
                    link = str(href)
                    break
            if not link:
                continue
            url = urljoin(str(self.shop.url), link)
            img = card.select_one("img")
            name = img.get("alt") if img else None
            name = str(name).strip() if name is not None else ""
            price_el = card.select_one(".product-price .price")
            price_text = price_el.get_text(strip=True) if price_el else "0"
            price = parse_price(price_text)
            img = card.select_one("img")
            img_src = img.get("src") if img else None
            img_url = urljoin(str(self.shop.url), str(img_src)) if img_src else None
            out.append(
                Product(
                    id=f"bomba:{link}",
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