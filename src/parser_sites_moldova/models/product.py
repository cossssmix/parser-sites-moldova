"""Product data models."""

from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class ProductSpec(BaseModel):
    """A single technical specification of a product."""

    model_config = ConfigDict(frozen=True)

    key: str
    value: str
    unit: str | None = None


class Product(BaseModel):
    """A product scraped from a Moldova online shop."""

    model_config = ConfigDict(frozen=True, str_strip_whitespace=True)

    id: str = Field(description="Stable id: shop_id + sku or url hash")
    shop_id: str
    name: str
    url: HttpUrl
    price: Decimal = Field(ge=0)
    currency: str = Field(default="MDL", min_length=3, max_length=3)
    availability: bool = True
    image_url: HttpUrl | None = None
    specs: dict[str, Any] = Field(default_factory=dict)
    scraped_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    @property
    def price_float(self) -> float:
        return float(self.price)