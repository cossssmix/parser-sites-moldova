"""Browser factory for Cloudflare-protected targets.

Escalation order:
1. curl_cffi HTTP (see browser.http) - cheapest, no JS.
2. nodriver - async CDP, no WebDriver, inherits real hardware fingerprint.
3. camoufox - patched Firefox with strong fingerprint spoofing (slow startup).

All browsers are created lazily and must be closed by the caller.
"""

from __future__ import annotations

from typing import Any, Literal

BrowserKind = Literal["nodriver", "camoufox"]


async def open_nodriver(headless: bool = True, proxy: str | None = None) -> Any:
    """Open a nodriver browser instance."""
    import nodriver as uc

    browser = await uc.start(headless=headless, proxy=proxy)
    return browser


async def open_camoufox(headless: bool = True, proxy: str | None = None) -> Any:
    """Open a camoufox browser instance."""
    from camoufox.async_api import AsyncCamoufox

    browser = AsyncCamoufox(headless=headless, proxy=proxy)
    return await browser.__aenter__()


def is_cloudflare_challenge(html: str) -> bool:
    """Heuristic detection of a Cloudflare interstitial/challenge page."""
    markers = (
        "cf-browser-verification",
        "cf_chl_opt",
        "Just a moment",
        "challenge-platform",
        "cdn-cgi/challenge-platform",
        "turnstile",
    )
    lowered = html.lower()
    return any(m.lower() in lowered for m in markers)