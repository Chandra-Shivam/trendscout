from mcp_catalog.catalog import get_product, search_products


def test_search_black_blazer_under_price_returns_only_matching_item():
    assert [p["id"] for p in search_products("black blazer", 3000)] == [1529]


def test_search_blazer_without_price_limit_returns_all_blazers():
    assert [p["id"] for p in search_products("blazer", None)] == [1529, 2210]


def test_search_with_no_match_returns_empty_list():
    assert search_products("jeans", None) == []


def test_get_product_returns_first_catalogue_item():
    assert get_product(1529)["name"] == "Oversized Black Blazer"


def test_get_product_returns_item_that_is_not_first():
    assert get_product(2210)["name"] == "Beige Linen Blazer"


def test_get_product_unknown_id_returns_error():
    assert "error" in get_product(99999)
