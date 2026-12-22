"""Adamo.md scraper (Cloudflare-protected; products via JSON-LD)."""

from __future__ import annotations

import json
from decimal import Decimal
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from pydantic import HttpUrl

from ..browser.factory import open_nodriver
from ..models import Product, SearchQuery
from .base import BaseScraper


class AdamoScraper(BaseScraper):
    async def search(self, query: SearchQuery) -> list[Product]:
        browser = await open_nodriver(headless=True)
        try:
            page = await browser.get(f"{str(self.shop.url).rstrip('/')}/ro/category/laptops")
            await page.sleep(10)
            html = await page.get_content()
        finally:
            await browser.stop()
        return self.parse_search(html, query)

    def parse_search(self, html: str, query: SearchQuery) -> list[Product]:
        soup = BeautifulSoup(html, "lxml")
        out: list[Product] = []
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string or "")
            except json.JSONDecodeError:
                continue
            # Support both direct ItemList and @graph-wrapped.
            item_lists = []
            if data.get("@type") == "ItemList":
                item_lists.append(data)
            for node in data.get("@graph", []):
                if node.get("@type") == "CollectionPage":
                    main = node.get("mainEntity", {})
                    if main.get("@type") == "ItemList":
                        item_lists.append(main)
                if node.get("@type") == "ItemList":
                    item_lists.append(node)
            for il in item_lists:
                for el in il.get("itemListElement", []):
                    item = el.get("item", {})
                    name = item.get("name")
                    if not name:
                        continue
                    if query.query.lower() not in name.lower():
                        continue
                    url = item.get("url")
                    if not url:
                        continue
                    url = urljoin(str(self.shop.url), str(url))
                    offers = item.get("offers", {})
                    price = offers.get("price", 0)
                    image = item.get("image")
                    img_url = urljoin(str(self.shop.url), str(image)) if image else None
                    out.append(
                        Product(
                            id=f"adamo:{url}",
                            shop_id=self.shop.id,
                            name=str(name),
                            url=HttpUrl(url),
                            price=Decimal(str(price)),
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