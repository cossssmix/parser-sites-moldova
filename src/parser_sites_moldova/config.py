"""Project configuration and shop registry."""

from __future__ import annotations

from pydantic import HttpUrl

from .models import Platform, Shop

SHOPS: list[Shop] = [
    Shop(id="darwin", name="Darwin", url=HttpUrl("https://darwin.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="maximum", name="Maximum", url=HttpUrl("https://maximum.md"), platform=Platform.NGINX),
    Shop(id="enter", name="Enter", url=HttpUrl("https://enter.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="bomba", name="Bomba", url=HttpUrl("https://bomba.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="ultra", name="Ultra", url=HttpUrl("https://ultra.md"), platform=Platform.CUSTOM, has_public_api=True, api_base_url=HttpUrl("https://eshop.ultra.md")),
    Shop(id="alo", name="ALO", url=HttpUrl("https://alo.md"), platform=Platform.NGINX),
    Shop(id="smart", name="Smart.md", url=HttpUrl("https://smart.md"), platform=Platform.NGINX),
    Shop(id="atehno", name="Atehno", url=HttpUrl("https://atehno.md"), platform=Platform.NGINX),
    Shop(id="neocomputer", name="NeoComputer", url=HttpUrl("https://neocomputer.md"), platform=Platform.OPENCART),
    Shop(id="xstore", name="Xstore", url=HttpUrl("https://xstore.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="pandashop", name="PandaShop", url=HttpUrl("https://pandashop.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="cactus", name="Cactus", url=HttpUrl("https://cactus.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="accent", name="Accent Electronic", url=HttpUrl("https://accent.md"), platform=Platform.OPENCART),
    Shop(id="geek", name="Geek.md", url=HttpUrl("https://geek.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="itunexx", name="ITUNEXX", url=HttpUrl("https://itunexx.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="fantastic", name="Fantastic", url=HttpUrl("https://fantastic.md"), platform=Platform.NGINX),
    Shop(id="netshop", name="Netshop", url=HttpUrl("https://netshop.md"), platform=Platform.WORDPRESS),
    Shop(id="tud", name="TUD", url=HttpUrl("https://tud.md"), platform=Platform.NGINX),
    Shop(id="megashop", name="Megashop", url=HttpUrl("https://megashop.md"), platform=Platform.WORDPRESS, cloudflare=True),
    Shop(id="comtel", name="Comtel", url=HttpUrl("https://comtel.md"), platform=Platform.LARAVEL),
    Shop(id="adamo", name="Adamo", url=HttpUrl("https://adamo.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
    Shop(id="bilgicom", name="Bilgicom", url=HttpUrl("https://bilgicom.md"), platform=Platform.BITRIX),
    Shop(id="doxyterra", name="DoxyTerra", url=HttpUrl("https://doxyterra.md"), platform=Platform.HOROSHOP),
    Shop(id="unicom", name="Unicom", url=HttpUrl("https://unicom.md"), platform=Platform.OPENCART),
    Shop(id="openbox", name="OpenBox", url=HttpUrl("https://openbox.md"), platform=Platform.CLOUDFLARE, cloudflare=True),
]

SHOP_BY_ID = {s.id: s for s in SHOPS}