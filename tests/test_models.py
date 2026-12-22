from decimal import Decimal

from parser_sites_moldova.models import Product, SearchQuery, Shop


def test_product_model() -> None:
    p = Product(id="x", shop_id="darwin", name="Laptop", url="https://example.com/p", price=Decimal("100.5"))
    assert p.currency == "MDL"
    assert p.price_float == 100.5


def test_search_query_defaults() -> None:
    q = SearchQuery(query="laptop")
    assert q.sort.value == "price_asc"


def test_shop_model() -> None:
    s = Shop(id="x", name="X", url="https://x.md")
    assert s.cloudflare is False