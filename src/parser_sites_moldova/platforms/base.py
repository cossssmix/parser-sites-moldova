"""Platform-level scraper helpers."""

from __future__ import annotations

from abc import abstractmethod
from typing import Any

from ..browser.factory import is_cloudflare_challenge
from ..browser.http import HttpClient
from ..models import SearchQuery
from ..scrapers.base import BaseScraper


class PlatformScraper(BaseScraper):
    """Base scraper that tries HTTP first, then a real browser on CF challenge."""

    async def _fetch_html(self, url: str) -> str:
        # Tier 1: curl_cffi
        async with HttpClient(proxy=self.proxy) as client:
            resp = await client.get(url)
            text = resp.text
            if resp.status_code == 200 and not is_cloudflare_challenge(text):
                return text
        # Tier 2: browser (nodriver) - lazy import to keep import light
        browser: Any = await self._open_browser()
        try:
            page = await browser.get(url)  # type: ignore[union-attr]
            await page.sleep(2)  # type: ignore[union-attr]
            html = await page.get_content()  # type: ignore[union-attr]
            return html  # type: ignore[no-any-return]
        finally:
            try:
                browser.stop()  # type: ignore[union-attr]
            except Exception:  # noqa: BLE001, S110
                pass

    @abstractmethod
    async def search(self, query: SearchQuery):  # type: ignore[override]
        ...

    @abstractmethod
    async def fetch_product(self, url: str):
        ...

    async def _open_browser(self) -> object:
        from ..browser.factory import open_nodriver

        return await open_nodriver(headless=True, proxy=self.proxy)