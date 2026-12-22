# AGENTS.md

## Project

Parser Sites Moldova is an async Python project that finds the cheapest tech
products (laptops first, then other hardware) across all Moldova online shops.
Most target shops are protected by Cloudflare, so scraping is browser-first
with a cheap HTTP tier first.

## Goals

- Cover every Moldova electronics/IT shop listed in `docs/SHOPS.md`.
- Return normalized, comparable product data (price, specs) and rank by value.
- Keep scraping polite: respect robots.txt, rate limits, and site ToS.

## Repository layout

- `src/parser_sites_moldova/` - application code.
- `docs/` - architecture, rules, coding standards, tech stack, shops, Cloudflare notes.
- `tests/` - pytest suite (to be added).

## Tech stack

See `docs/TECH_STACK.md`. Summary: Python 3.13+, uv, Pydantic v2, httpx/curl_cffi,
nodriver/camoufox, BeautifulSoup, aiosqlite, Typer, Rich, structlog, tenacity,
pytest, ruff, mypy.

## Architecture

See `docs/ARCHITECTURE.md`. Summary: tiered fetching (HTTP -> browser),
platform-generic scrapers, per-shop overrides, registry, SQLite storage,
value ranking.

## Coding standards

See `docs/CODING_STANDARDS.md` and `docs/RULES.md`.

## Cloudflare bypass

See `docs/CLOUDFLARE_BYPASS.md`.

## Shop catalog

See `docs/SHOPS.md`.

## Agent instructions

- Prefer async I/O; never block the event loop.
- Use Pydantic models for all data crossing module boundaries.
- Add a new shop by registering it in `config.SHOPS` and (optionally) a
  dedicated scraper in `scrapers/`.
- Run `uv run ruff check .` and `uv run mypy src` before claiming done.
- Do not commit secrets or proxies; use env vars.