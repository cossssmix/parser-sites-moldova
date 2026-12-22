"""Shop metadata models."""

from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class Platform(StrEnum):
    CLOUDFLARE = "cloudflare"
    NGINX = "nginx"
    OPENCART = "opencart"
    WORDPRESS = "wordpress"
    BITRIX = "bitrix"
    HOROSHOP = "horoshop"
    LARAVEL = "laravel"
    CUSTOM = "custom"


class Shop(BaseModel):
    """A Moldova online shop supported by the project."""

    model_config = ConfigDict(frozen=True, str_strip_whitespace=True)

    id: str
    name: str
    url: HttpUrl
    platform: Platform = Platform.CUSTOM
    cloudflare: bool = False
    has_public_api: bool = False
    api_base_url: HttpUrl | None = None
    extra: dict[str, Any] = Field(default_factory=dict)