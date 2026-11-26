# Data

## Catalogue: Fashion Product Images (Small)
- Source: https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-small (Param Aggarwal)
- ~44k products: `images/<id>.jpg` + `styles.csv` (`id, gender, masterCategory, subCategory, articleType, baseColour, season, year, usage, productDisplayName`).
- Licence as stated on Kaggle: **MIT**.

### Caveats
- The MIT text on Kaggle names other copyright holders (template text), and the product photos originate from a retailer (Myntra). The licence can only cover what the uploader owns, so the images are treated as third-party content.
- Use: non-commercial portfolio project only.
- Images are **never committed** to this repo. `kagglehub` downloads them into its cache (`~/.cache/kagglehub/`), outside the repo; prepared output goes to `data/` (gitignored).
- A 5,000-product subset is loaded into Azure. `price_inr` is synthetic (see below), not real data.

### Data quality (explored in `notebooks/02_explore_dataset.ipynb`)
- 44,446 CSV rows, 44,441 images, no duplicate ids, no images without a row.
- 5 rows have no image (`12347, 39401, 39403, 39410, 39425`): dropped.
- 22 rows have 11-12 fields because `productDisplayName` contains unquoted commas. Columns 0-8 are always correct; fix with `r[:9] + [",".join(r[9:])]`.
- `myntradataset/` is a byte-identical duplicate of `images/` + `styles.csv`: ignored.
- Some fields are empty (full set: `season` 21, `year` 1, `usage` 1): stored as `null`.

### Preparation (`src/trendscout/prep.py`)
Run from the repo root: `python -m trendscout.prep` → `data/catalog.jsonl` (one JSON object per line).

1. `load_products`: read `styles.csv`, repair comma-split names, drop rows without an image → 44,441 products.
2. `select_subset`: keep `masterCategory` Apparel + Footwear (30,617), then a seeded random sample (`seed=42`) of 5,000 (about 70:30 Apparel:Footwear).
3. `to_catalog_item`: rename to snake_case, `id`/`year` → int, empty → `null`, add `price_inr`.

Output fields: `id, name, gender, category, article_type, colour, season, year, usage, price_inr` (~1.1 MB).

**Synthetic price:** `price_inr(id, article_type)` picks a value from a per-`article_type` range in `PRICE_RANGES` (fallback `DEFAULT_RANGE`), using `random.Random(id)`, and rounds it to end in 99. The same product always gets the same price; changing a range changes prices but not which products are selected.

**Reproducible:** same input + same seed + same ranges → byte-identical file (check with `shasum data/catalog.jsonl`).

## Vision eval images: Fashionpedia (Stage 5)
- Annotations: CC BY 4.0. Underlying photos come from Flickr and stock sites with their own licences; same rules apply (not committed, attribution in README).
