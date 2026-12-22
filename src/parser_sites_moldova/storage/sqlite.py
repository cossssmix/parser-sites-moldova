"""SQLite storage for scraped products."""

from __future__ import annotations

import json
from pathlib import Path

import aiosqlite

from ..models import Product


class ProductStore:
    def __init__(self, db_path: str | Path = "data/products.db") -> None:
        self.db_path = Path(db_path)

    async def init(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    id TEXT PRIMARY KEY,
                    shop_id TEXT NOT NULL,
                    name TEXT NOT NULL,
                    url TEXT NOT NULL,
                    price REAL NOT NULL,
                    currency TEXT NOT NULL,
                    availability INTEGER NOT NULL,
                    image_url TEXT,
                    specs TEXT NOT NULL,
                    scraped_at TEXT NOT NULL
                )
                """
            )
            await db.commit()

    async def save(self, products: list[Product]) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.executemany(
                """
                INSERT INTO products (id, shop_id, name, url, price, currency, availability, image_url, specs, scraped_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    price=excluded.price,
                    availability=excluded.availability,
                    specs=excluded.specs,
                    scraped_at=excluded.scraped_at
                """,
                [
                    (
                        p.id,
                        p.shop_id,
                        p.name,
                        str(p.url),
                        float(p.price),
                        p.currency,
                        int(p.availability),
                        str(p.image_url) if p.image_url else None,
                        json.dumps(p.specs, ensure_ascii=False),
                        p.scraped_at.isoformat(),
                    )
                    for p in products
                ],
            )
            await db.commit()

    async def cheapest(self, limit: int = 20) -> list[dict]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            cur = await db.execute(
                "SELECT * FROM products ORDER BY price ASC LIMIT ?", (limit,)
            )
            rows = await cur.fetchall()
            return [dict(r) for r in rows]