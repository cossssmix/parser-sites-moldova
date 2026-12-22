"""Enter.md / enter.online scraper (Cloudflare-protected)."""

from __future__ import annotations

import html as _html
import json
from decimal import Decimal
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..browser.factory import open_nodriver
from ..models import Product, SearchQuery
from .base import BaseScraper


class EnterScraper(BaseScraper):
    async def search(self, query: SearchQuery) -> list[Product]:
        browser = await open_nodriver(headless=True)
        try:
            page = await browser.get(str(self.shop.url))
            await page.sleep(15)
            inputs = await page.query_selector_all('input[placeholder*="Caută"]')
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
        for card in soup.select("[data-gtm]"):
            gtm = card.get("data-gtm")
            name = None
            price = None
            if gtm:
                try:
                    data = json.loads(_html.unescape(str(gtm)))
                    ecommerce = data.get("ecommerce", {})
                    price = ecommerce.get("value") or ecommerce.get("items", [{}])[0].get("price")
                    item = (ecommerce.get("items") or [{}])[0]
                    name = item.get("item_name")
                except (json.JSONDecodeError, AttributeError):
                    pass
            link = None
            for a in card.select("a[href]"):
                href = a.get("href")
                if href and "/laptop" in str(href).lower() or (href and "/produs" in str(href).lower()):
                    link = str(href)
                    break
            if not link:
                # fallback: any non-asset href
                for a in card.select("a[href]"):
                    href = a.get("href")
                    if href and "enter.online" in str(href) and "build/assets" not in str(href):
                        link = str(href)
                        break
            if not link:
                continue
            url = urljoin(str(self.shop.url), link)
            img = card.select_one("img")
            img_src = img.get("src") if img else None
            img_url = urljoin(str(self.shop.url), str(img_src)) if img_src else None
            if not name:
                name = (img.get("alt") if img else None) or "product"
            out.append(
                Product(
                    id=f"enter:{link}",
                    shop_id=self.shop.id,
                    name=str(name),
                    url=HttpUrl(url),
                    price=Decimal(str(price or 0)),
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