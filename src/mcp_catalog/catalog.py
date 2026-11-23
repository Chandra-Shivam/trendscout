CATALOG = [
    {
        "id": 1529,
        "name": "Oversized Black Blazer",
        "articleType": "Blazers",
        "baseColour": "Black",
        "price_inr": 2799,
    },
    {
        "id": 2210,
        "name": "Beige Linen Blazer",
        "articleType": "Blazers",
        "baseColour": "Beige",
        "price_inr": 3499,
    },
    {
        "id": 3104,
        "name": "Wide-leg Trousers",
        "articleType": "Trousers",
        "baseColour": "Black",
        "price_inr": 1899,
    },
]


def search_products(query: str, max_price_inr: int | None) -> list[dict]:
    results = []
    for product in CATALOG:
        name_matches = query.lower() in product["name"].lower()
        price_ok = max_price_inr is None or product["price_inr"] <= max_price_inr
        if name_matches and price_ok:
            results.append(product)
    return results


def get_product(product_id: int) -> dict:
    for product in CATALOG:
        if product_id == product["id"]:
            return product

    return {"error": f"Product {product_id} not found."}
