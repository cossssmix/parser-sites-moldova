"""Lightweight async HTTP client with TLS impersonation (curl_cffi).

Used as the first, cheapest scraping tier before escalating to a real
browser for Cloudflare-protected pages.
"""

from __future__ import annotations

from typing import Any, Self

from curl_cffi.requests import AsyncSession

_DEFAULT_IMPERSONATE = "chrome124"


class HttpClient:
    """Thin wrapper around curl_cffi AsyncSession."""

    def __init__(
        self,
        *,
        impersonate: str = _DEFAULT_IMPERSONATE,
        proxy: str | None = None,
        timeout: float = 30.0,
    ) -> None:
        self._impersonate = impersonate
        self._proxy = proxy
        self._timeout = timeout
        self._session: AsyncSession | None = None

    async def __aenter__(self) -> Self:
        proxies = {"https": self._proxy, "http": self._proxy} if self._proxy else None
        self._session = AsyncSession(
            impersonate=self._impersonate,
            proxies=proxies,  # type: ignore[arg-type]
            timeout=self._timeout,
        )
        return self

    async def __aexit__(self, *exc: object) -> None:
        if self._session is not None:
            await self._session.close()
            self._session = None

    async def get(self, url: str, **kwargs: Any) -> Any:
        if self._session is None:
            raise RuntimeError("HttpClient not entered")
        return await self._session.get(url, **kwargs)

    async def post(self, url: str, **kwargs: Any) -> Any:
        if self._session is None:
            raise RuntimeError("HttpClient not entered")
        return await self._session.post(url, **kwargs)