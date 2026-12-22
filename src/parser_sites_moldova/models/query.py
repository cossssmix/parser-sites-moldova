"""Search query models."""

from __future__ import annotations

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class SortBy(StrEnum):
    PRICE_ASC = "price_asc"
    PRICE_DESC = "price_desc"
    VALUE = "value"  # best price/spec ratio


class SearchQuery(BaseModel):
    """User search request."""

    model_config = ConfigDict(frozen=True, str_strip_whitespace=True)

    query: str = Field(min_length=1)
    category: Literal["laptop", "desktop", "component", "peripheral", "any"] = "any"
    max_price: float | None = Field(default=None, ge=0)
    min_ram_gb: int | None = Field(default=None, ge=0)
    min_storage_gb: int | None = Field(default=None, ge=0)
    sort: SortBy = SortBy.PRICE_ASC
    limit: int = Field(default=50, ge=1, le=500)