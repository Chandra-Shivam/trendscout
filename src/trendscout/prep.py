import csv
import json
import random
from pathlib import Path

import kagglehub

KEEP_CATEGORIES = {"Apparel", "Footwear"}

PRICE_RANGES = {
    "Socks": (99, 499),
    "Tshirts": (399, 1499),
    "Jeans": (999, 3499),
    "Blazers": (2499, 5999),
    "Shirts": (1299, 4999),
    "Casual Shoes": (5999, 29999),
    "Shorts": (999, 1999),
    "Caps": (499, 1999),
    "Sports Shoes": (6999, 49999),
    "Kurtas": (999, 2999),
    "Tops": (499, 999),
    "Heels": (999, 2999),
    "Flip Flops": (1999, 3999),
    "Briefs": (999, 2999),
    "Sandals": (2999, 6999),
    "Formal Shoes": (2999, 10999),
    "Trousers": (1999, 5999),
    "Flats": (999, 1999),
}

DEFAULT_RANGE = (499, 2999)


def price_inr(product_id: int, article_type: str) -> int:
    low, high = PRICE_RANGES.get(article_type, DEFAULT_RANGE)
    rng = random.Random(product_id)
    price = rng.randint(low, high)
    round_off = price // 100 * 100 + 99
    return round_off


def fix_row(r: list[str]) -> list[str]:
    sliced = r[:9]
    rest = r[9:]
    result = ",".join(rest)
    return sliced + [result]


def load_products(csv_path: Path, image_ids: set[str]) -> list[dict]:
    """Read styles.csv, repair names containing commas, drop rows without an image."""
    products = []
    with open(csv_path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        for r in reader:
            r = fix_row(r)
            if r[0] not in image_ids:
                continue
            products.append(dict(zip(header, r)))
    return products


def select_subset(products: list[dict], n: int, seed: int = 42) -> list[dict]:
    kept = [p for p in products if p["masterCategory"] in KEEP_CATEGORIES]
    return random.Random(seed).sample(kept, n)


def to_catalog_item(p: dict) -> dict:
    product_id = int(p["id"])
    return {
        "id": product_id,
        "name": p["productDisplayName"],
        "gender": p["gender"],
        "category": p["masterCategory"],
        "article_type": p["articleType"],
        "colour": p["baseColour"],
        "season": p["season"] if p["season"] else None,
        "year": int(p["year"]) if p["year"] != "" else None,
        "usage": p["usage"] or None,
        "price_inr": price_inr(product_id, p["articleType"]),
    }


def main() -> None:
    root = Path(kagglehub.dataset_download("paramaggarwal/fashion-product-images-small"))
    image_ids = {p.stem for p in (root / "images").glob("*.jpg")}
    products = load_products(root / "styles.csv", image_ids)
    subset = select_subset(products, 5000)

    out = Path("data/catalog.jsonl")
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        for p in subset:
            json_value = to_catalog_item(p)
            str_value = json.dumps(json_value)
            f.write(str_value + "\n")
    print(f"wrote {len(subset)} products to {out}")


if __name__ == "__main__":
    main()
