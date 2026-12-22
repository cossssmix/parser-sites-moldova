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