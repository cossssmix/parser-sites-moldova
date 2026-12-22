from parser_sites_moldova.config import SHOP_BY_ID, SHOPS


def test_shops_non_empty() -> None:
    assert len(SHOPS) >= 20


def test_shop_ids_unique() -> None:
    ids = [s.id for s in SHOPS]
    assert len(ids) == len(set(ids))


def test_shop_by_id() -> None:
    assert "darwin" in SHOP_BY_ID
    assert SHOP_BY_ID["darwin"].cloudflare is True