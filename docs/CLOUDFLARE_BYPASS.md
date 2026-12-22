# CLOUDFLARE BYPASS

## Strategy

1. curl_cffi async with Chrome impersonation + realistic headers.
2. Detect challenge via markers (`cf_chl_opt`, `Just a moment`, turnstile).
3. Escalate to nodriver (async CDP) for challenge solving.
4. Use camoufox for heavy fingerprinting / headless deployments.

## Operational notes

- Match timezone and language to proxy exit IP.
- Block or proxy WebRTC to avoid real-IP leak.
- Keep `cf_clearance` cookie per session; solve IP must match request IP.
- Turnstile tokens are single-use, 5-min TTL, server-validated; cannot be forged.
- Residential proxies recommended; datacenter IPs are flagged.

## Tools considered

nodriver, camoufox, patchright, playwright-stealth (weak), cloudscraper (legacy), scrapy-playwright (rendering only).

## Validation (2026-12-22)

- curl_cffi: Maximum.md -> 200 OK; Darwin.md -> 403 Cloudflare challenge (detected).
- nodriver + Playwright Chromium (headless/headless=new): Darwin.md -> still 403 challenge.
- Playwright Firefox (headless): Darwin.md -> still 403 challenge.
- Patchright Chromium (headless): Darwin.md -> still 403 challenge.
- cloudscraper: Darwin.md -> 403 challenge.
- camoufox (headless): Darwin.md -> still 403 challenge.
- camoufox (virtual/headed): requires Xvfb, not available in this environment.
- Conclusion: Cloudflare managed challenge is not solvable in this headless environment. CF shops need a headed/anti-detect browser with Xvfb or residential proxy + Turnstile solving; generic fetcher already escalates to browser automatically.