"""Browser factory for Cloudflare-protected targets.

Escalation order:
1. curl_cffi HTTP (see browser.http) - cheapest, no JS.
2. zendriver - async CDP, no WebDriver, patched for Cloudflare.
3. camoufox - patched Firefox with strong fingerprint spoofing (slow startup).

All browsers are created lazily and must be closed by the caller.
"""

from __future__ import annotations

from typing import Any, Literal

BrowserKind = Literal["zendriver", "camoufox"]


async def open_zendriver(
    headless: bool = True,
    proxy: str | None = None,
    browser_executable_path: str | None = None,
) -> Any:
    """Open a zendriver browser instance."""
    import os

    import zendriver as zd

    path = browser_executable_path or os.getenv("BROWSER_EXECUTABLE_PATH")
    if not path:
        # Prefer Playwright's Chromium if available.
        candidate = "/home/pc/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome"
        if os.path.exists(candidate):
            path = candidate
    if path:
        browser = await zd.start(
            headless=headless,
            proxy=proxy,
            sandbox=False,
            browser_executable_path=path,
        )
    else:
        browser = await zd.start(headless=headless, proxy=proxy, sandbox=False)
    return browser


# Backwards-compatible alias.
open_nodriver = open_zendriver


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