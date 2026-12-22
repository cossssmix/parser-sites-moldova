"""Cactus.md scraper (JSON API)."""

from __future__ import annotations

import json
from decimal import Decimal
from urllib.parse import quote_plus, urljoin

from pydantic import HttpUrl

from ..browser.http import HttpClient
from ..models import Product, SearchQuery
from .base import BaseScraper


class CactusScraper(BaseScraper):
    def api_url(self, query: SearchQuery) -> str:
        base = str(self.shop.url).rstrip("/")
        return f"{base}/Api/Products.ashx?cmd=search&limit={query.limit}&q={quote_plus(query.query)}&lng=ro&modelMatch=1"

    async def search(self, query: SearchQuery) -> list[Product]:
        async with HttpClient() as client:
            resp = await client.get(self.api_url(query))
        data = json.loads(resp.text)
        out: list[Product] = []
        q = query.query.lower()
        for group in data:
            for p in group.get("Products", []):
                name = p.get("Name")
                if not name:
                    continue
                if q and q not in str(name).lower():
                    continue
                url = urljoin(str(self.shop.url), str(p.get("URL", "")))
                img = p.get("ImgMini") or p.get("Img")
                img_url = urljoin(str(self.shop.url), str(img)) if img else None
                out.append(
                    Product(
                        id=f"cactus:{p.get('ID')}",
                        shop_id=self.shop.id,
                        name=str(name),
                        url=HttpUrl(url),
                        price=Decimal(str(p.get("Price", 0))),
                        currency="MDL",
                        availability=bool(p.get("InStock", True)),
                        image_url=HttpUrl(img_url) if img_url else None,
                    )
                )
                if len(out) >= query.limit:
                    break
            if len(out) >= query.limit:
                break
        return out

    async def fetch_product(self, url: str) -> Product | None:
        return None

    async def close(self) -> None:
        return None