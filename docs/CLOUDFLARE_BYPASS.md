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
- nodriver: unavailable (no Chrome/Chromium binary in environment).
- camoufox: browser runtime download timed out in this environment (300s); validation pending. Use system Firefox or pre-download runtime.
- Conclusion: non-CF shops parse via HTTP; CF shops require camoufox/nodriver runtime.