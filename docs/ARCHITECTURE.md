# ARCHITECTURE

## Overview

Async pipeline:

1. CLI receives a `SearchQuery`.
2. `scrapers.registry.all_scrapers()` instantiates one scraper per shop.
3. Each scraper fetches search pages using tiered fetching.
4. Parsed `Product` objects are normalized and stored in SQLite.
5. Ranking sorts by price or value (price/spec).

## Modules

- `models/` - Pydantic models: `Product`, `Shop`, `SearchQuery`.
- `config.py` - shop registry.
- `browser/` - HTTP (curl_cffi) + browser factory (nodriver/camoufox) + CF detection.
- `platforms/` - generic platform scrapers; per-shop overrides.
- `scrapers/` - base contract + registry.
- `storage/` - SQLite persistence.
- `ranking/` - value scoring.
- `cli.py` - Typer commands.

## Fetching tiers

1. curl_cffi async with Chrome TLS impersonation (cheapest).
2. If Cloudflare challenge detected or HTTP fails, escalate to nodriver.
3. For heavy fingerprinting, use camoufox.

## Data flow

`SearchQuery` -> list of scrapers -> list of `Product` -> `ProductStore.save` -> query/rank.