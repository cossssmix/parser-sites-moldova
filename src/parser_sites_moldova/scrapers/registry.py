"""Scraper registry: shop_id -> scraper class."""

from __future__ import annotations

from ..config import SHOP_BY_ID
from ..models import Shop
from ..platforms.adamo import AdamoScraper
from ..platforms.atehno import AtehnoScraper
from ..platforms.bomba import BombaScraper
from ..platforms.cactus import CactusScraper
from ..platforms.comtel import ComtelScraper
from ..platforms.darwin import DarwinScraper
from ..platforms.enter import EnterScraper
from ..platforms.geek import GeekScraper
from ..platforms.generic import GenericScraper
from ..platforms.horoshop import HoroshopScraper
from ..platforms.maximum import MaximumScraper
from ..platforms.opencart import OpenCartScraper
from ..platforms.pandashop import PandaShopScraper
from ..platforms.smart import SmartScraper
from ..platforms.ultra import UltraScraper
from ..platforms.woocommerce import WooCommerceScraper
from ..platforms.xstore import XstoreScraper
from .base import BaseScraper

REGISTRY: dict[str, type[BaseScraper]] = {}

# Dedicated scrapers
REGISTRY["ultra"] = UltraScraper
REGISTRY["maximum"] = MaximumScraper
REGISTRY["neocomputer"] = OpenCartScraper
REGISTRY["accent"] = OpenCartScraper
REGISTRY["unicom"] = OpenCartScraper
REGISTRY["netshop"] = WooCommerceScraper
REGISTRY["megashop"] = WooCommerceScraper
REGISTRY["doxyterra"] = HoroshopScraper
REGISTRY["atehno"] = AtehnoScraper
REGISTRY["bomba"] = BombaScraper
REGISTRY["cactus"] = CactusScraper
REGISTRY["comtel"] = ComtelScraper
REGISTRY["darwin"] = DarwinScraper
REGISTRY["enter"] = EnterScraper
REGISTRY["geek"] = GeekScraper
REGISTRY["adamo"] = AdamoScraper
REGISTRY["pandashop"] = PandaShopScraper
REGISTRY["smart"] = SmartScraper
REGISTRY["xstore"] = XstoreScraper


def register(shop_id: str, cls: type[BaseScraper]) -> None:
    REGISTRY[shop_id] = cls


def get_scraper(shop_id: str, *, proxy: str | None = None) -> BaseScraper:
    shop: Shop = SHOP_BY_ID[shop_id]
    cls = REGISTRY.get(shop_id, GenericScraper)
    return cls(shop, proxy=proxy)


def all_scrapers(*, proxy: str | None = None) -> list[BaseScraper]:
    return [get_scraper(s.id, proxy=proxy) for s in SHOP_BY_ID.values()]