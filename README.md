# Parser Sites Moldova

Find the cheapest tech products (laptops and more) across all Moldova online shops.

## Features

- Async scrapers for 25+ Moldova shops.
- Cloudflare bypass: curl_cffi TLS impersonation first, then nodriver/camoufox.
- Pydantic data models, SQLite storage, value ranking.
- CLI via Typer.

## Quick start

```bash
uv sync
uv run parser-sites-moldova shops
uv run parser-sites-moldova search "laptop" --limit 50
uv run parser-sites-moldova cheapest
```

## Docs

See `docs/` and `AGENTS.md`.