"""Command-line interface."""

from __future__ import annotations

import asyncio

import typer
from rich.console import Console
from rich.table import Table

from .config import SHOPS
from .models import SearchQuery
from .scrapers.registry import all_scrapers
from .storage.sqlite import ProductStore

app = typer.Typer(help="Parser Sites Moldova - cheapest tech products across MD shops")
console = Console()


@app.command()
def shops() -> None:
    """List supported shops."""
    table = Table("id", "name", "platform", "cloudflare")
    for s in SHOPS:
        table.add_row(s.id, s.name, s.platform.value, str(s.cloudflare))
    console.print(table)


@app.command()
def search(
    query: str,
    limit: int = typer.Option(20, help="Max results"),
    proxy: str | None = typer.Option(None, help="Proxy URL"),
) -> None:
    """Search all shops and store results."""
    q = SearchQuery(query=query, limit=limit)

    async def _run() -> None:
        store = ProductStore()
        await store.init()
        products = []
        for scraper in all_scrapers(proxy=proxy):
            try:
                async with scraper:
                    found = await scraper.search(q)
                    products.extend(found)
                    console.print(f"[green]{scraper.shop.id}[/]: {len(found)}")
            except Exception as exc:  # noqa: BLE001
                console.print(f"[red]{scraper.shop.id}[/]: {exc}")
        await store.save(products)
        console.print(f"Total: {len(products)}")

    asyncio.run(_run())


@app.command()
def cheapest(limit: int = typer.Option(20, help="Number of results")) -> None:
    """Show cheapest stored products."""
    async def _run() -> None:
        store = ProductStore()
        await store.init()
        rows = await store.cheapest(limit)
        table = Table("shop", "price", "name")
        for r in rows:
            table.add_row(r["shop_id"], str(r["price"]), r["name"])
        console.print(table)

    asyncio.run(_run())


def main() -> None:
    app()


if __name__ == "__main__":
    main()