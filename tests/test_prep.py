import pytest

from trendscout.prep import (
    DEFAULT_RANGE,
    PRICE_RANGES,
    load_products,
    price_inr,
    select_subset,
    to_catalog_item,
)


def test_price_is_deterministic():
    assert price_inr(15970, "Blazers") == price_inr(15970, "Blazers")


def test_blazer_costs_more_than_socks():
    assert price_inr(1, "Blazers") > price_inr(1, "Socks")


def test_unknown_article_type_uses_default_range():
    assert 499 <= price_inr(1, "Umbrellas") <= 2999


def test_price_ends_in_99():
    assert price_inr(42, "Jeans") % 100 == 99


def test_all_ranges_end_in_99():
    ranges = [*PRICE_RANGES.items(), ("DEFAULT", DEFAULT_RANGE)]
    for name, (low, high) in ranges:
        assert low % 100 == 99, f"{name} low={low}"
        assert high % 100 == 99, f"{name} high={high}"


HEADER = "id,gender,masterCategory,subCategory,articleType,baseColour,season,year,usage,productDisplayName\n"


def test_load_products_fixes_commas_and_drops_missing_images(tmp_path):
    csv_file = tmp_path / "styles.csv"
    csv_file.write_text(
        HEADER
        + "1,Men,Apparel,Topwear,Tshirts,White,Summer,2011,Casual,Plain Tee\n"
        + "2,Men,Apparel,Topwear,Tshirts,Black,Summer,2011,Casual,Be Reasonable,Do It My Way\n"
        + "3,Men,Apparel,Topwear,Tshirts,Red,Summer,2011,Casual,No Image Tee\n",
        encoding="utf-8",
    )
    products = load_products(csv_file, image_ids={"1", "2"})
    assert [p["id"] for p in products] == ["1", "2"]
    assert products[1]["productDisplayName"] == "Be Reasonable,Do It My Way"


def _p(id_, category):
    return {"id": id_, "masterCategory": category}


def test_select_subset_keeps_only_apparel_and_footwear():
    items = [_p("1", "Apparel"), _p("2", "Footwear"), _p("3", "Accessories")]
    assert {p["id"] for p in select_subset(items, 2)} == {"1", "2"}


def test_select_subset_is_same_for_same_seed():
    items = [_p(str(i), "Apparel") for i in range(100)]
    assert select_subset(items, 10, seed=1) == select_subset(items, 10, seed=1)


def test_select_subset_asking_for_more_than_available_raises():
    items = [_p("1", "Apparel"), _p("2", "Footwear"), _p("3", "Accessories")]
    with pytest.raises(ValueError):
        select_subset(items, 5)


RAW = {
    "id": "15970",
    "gender": "Men",
    "masterCategory": "Apparel",
    "subCategory": "Topwear",
    "articleType": "Shirts",
    "baseColour": "Navy Blue",
    "season": "Fall",
    "year": "2011",
    "usage": "Casual",
    "productDisplayName": "Turtle Check Men Navy Blue Shirt",
}


def test_to_catalog_item_converts_types_and_adds_price():
    item = to_catalog_item(RAW)
    assert item["id"] == 15970
    assert item["year"] == 2011
    assert item["price_inr"] == price_inr(15970, "Shirts")


def test_to_catalog_item_empty_fields_become_none():
    item = to_catalog_item({**RAW, "season": "", "year": ""})
    assert item["season"] is None
    assert item["year"] is None
