# Data

## Catalogue: Fashion Product Images (Small)
- Source: https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-small (Param Aggarwal)
- ~44k products: `images/<id>.jpg` + `styles.csv` (`id, gender, masterCategory, subCategory, articleType, baseColour, season, year, usage, productDisplayName`).
- Licence as stated on Kaggle: **MIT**.

### Caveats
- The MIT text on Kaggle names other copyright holders (template text), and the product photos originate from a retailer (Myntra). The licence can only cover what the uploader owns, so the images are treated as third-party content.
- Use: non-commercial portfolio project only.
- Images are **never committed** to this repo. They are downloaded by script into `data/` (gitignored).
- A ~5k-product subset is loaded into Azure. `price_inr` is synthetic (added by the loader), not real data.

## Vision eval images: Fashionpedia (Stage 5)
- Annotations: CC BY 4.0. Underlying photos come from Flickr and stock sites with their own licences; same rules apply (not committed, attribution in README).
