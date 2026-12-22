"""Ultra Moldova scraper using the documented B2B REST API (eshop.ultra.md)."""

from __future__ import annotations

import json
import os
from decimal import Decimal
from typing import Any

import httpx
from pydantic import HttpUrl

from ..models import Product, SearchQuery
from ..scrapers.base import BaseScraper
from .generic import GenericScraper


class UltraScraper(BaseScraper):
    BASE = "https://eshop.ultra.md/api"

    def __init__(self, shop, *, proxy: str | None = None) -> None:
        super().__init__(shop, proxy=proxy)
        self._token: str | None = None
        self._client = httpx.AsyncClient(timeout=30.0, proxy=proxy)

    async def _auth(self) -> str:
        if self._token:
            return self._token
        username = os.getenv("ULTRA_USERNAME")
        password = os.getenv("ULTRA_PASSWORD")
        if not username or not password:
            raise RuntimeError("ULTRA_USERNAME/ULTRA_PASSWORD not set")
        resp = await self._client.post(
            f"{self.BASE}/auth/token",
            json={"username": username, "password": password},
        )
        resp.raise_for_status()
        data = resp.json()
        self._token = data["access_token"]
        return self._token

    async def _headers(self) -> dict[str, str]:
        token = await self._auth()
        return {"Authorization": f"Bearer {token}", "Accept": "application/json"}

    async def _fetch_products(self, limit: int = 1000) -> list[dict[str, Any]]:
        headers = await self._headers()
        out: list[dict[str, Any]] = []
        offset = 0
        while True:
            resp = await self._client.get(
                f"{self.BASE}/product",
                params={"limit": limit, "offset": offset, "in_stock": "true"},
                headers=headers,
            )
            resp.raise_for_status()
            page = resp.json()
            if not isinstance(page, list) or not page:
                break
            out.extend(page)
            if len(page) < limit:
                break
            offset += len(page)
        return out

    def _name(self, raw: Any) -> str:
        if isinstance(raw, str):
            try:
                obj = json.loads(raw)
                if isinstance(obj, dict):
                    return obj.get("ro") or obj.get("ru") or obj.get("en") or raw
            except json.JSONDecodeError:
                return raw
        if isinstance(raw, dict):
            return raw.get("ro") or raw.get("ru") or raw.get("en") or ""
        return str(raw)

    def _price(self, p: dict[str, Any]) -> tuple[float, str]:
        for key in ("fixed_price", "user_price", "promo_b2b"):
            val = p.get(key)
            if isinstance(val, dict):
                amount = val.get("amount") or val.get("price") or val.get("value")
                if amount is not None:
                    cur = val.get("currency", {})
                    code = cur.get("code") if isinstance(cur, dict) else (cur or "MDL")
                    return float(amount), str(code or "MDL")
        return 0.0, "MDL"

    def _specs(self, p: dict[str, Any]) -> dict[str, Any]:
        specs: dict[str, Any] = {}
        for group in p.get("property_groups", []) or []:
            for prop in group.get("properties", []) or []:
                name = prop.get("property_name") or prop.get("property_code")
                value = prop.get("value_name") or prop.get("value")
                if name:
                    specs[str(name)] = value
        return specs

    async def search(self, query: SearchQuery) -> list[Product]:
        products = await self._fetch_products()
        q = query.query.lower()
        out: list[Product] = []
        for p in products:
            name = self._name(p.get("product_name"))
            if q and q not in name.lower():
                continue
            price, currency = self._price(p)
            url = p.get("url") or f"{self.shop.url}/product/{p.get('ultra_uuid')}"
            out.append(
                Product(
                    id=f"ultra:{p.get('ultra_uuid') or p.get('ultra_code')}",
                    shop_id=self.shop.id,
                    name=name,
                    url=HttpUrl(url),
                    price=Decimal(str(price)),
                    currency=currency,
                    availability=(p.get("quantity") or 0) > 0,
                    image_url=(p.get("image_urls") or [None])[0],
                    specs=self._specs(p),
                )
            )
            if len(out) >= query.limit:
                break
        return out

    async def fetch_product(self, url: str) -> Product | None:
        return None

    async def close(self) -> None:
        await self._client.aclose()


# keep GenericScraper import used for fallback compatibility
_ = GenericScraper