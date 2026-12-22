# TECH STACK

## Core

- Python 3.13+
- uv (dependency/env management)
- Pydantic v2

## HTTP / scraping

- curl_cffi (async, TLS/HTTP2/3 impersonation)
- httpx (fallback)
- BeautifulSoup + lxml
- nodriver (async CDP, no WebDriver)
- camoufox (anti-detect Firefox)

## Storage

- aiosqlite (SQLite)

## CLI / UX

- Typer
- Rich
- structlog

## Resilience

- tenacity (retries/backoff)

## Dev / quality

- pytest, pytest-asyncio
- ruff
- mypy