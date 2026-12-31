# DhivanSTech Website

Jekyll site for the DhivanSTech catalogue and guides.

## Product Data

Product markdown files live in `_products/`. Build-time data is generated from that front matter:

```powershell
python scripts/build_catalog.py
python scripts/validate_products.py
```

The owner's Raspberry Pi reads Amazon every 3 hours and pushes `_data/amazon_feed.json`, which starts the sync (`scripts/sync_products.py`). This repo is public: the file holds the best sellers as an order and stock as in, low or out, never a count. The sync also runs those checks after updating products. It writes:

- `_data/catalog.json` - one normalized record per ASIN for templates and client-side widgets.
- `_data/history/<asin>.json` - append-only price snapshots.
- `_data/price_changes.json` - latest detected price changes for badges and `/deals/`.

Category rules live in `_data/categories.yml`.

## Trust and Commerce Surfaces

- Product pages always render a "Tested by DST" panel. List the `specs` keys DST has tested in `verified_specs`; optional `test_notes` and `datasheet_url` are also supported.
- The test methodology page lives at `/how-we-test/`.
- `/deals/` renders price drops and 90-day lows from generated data.
- `/compare/` reads `_data/catalog.json` and supports deep links such as `/compare/?asins=B0...,B0...`.
- `shop.md` supports category/spec facets from `_data/facets.yml`, stock filtering, and compare buttons.
- `_bundles/` pages render curated kits from ASIN references with live price and stock data.
- Guides are `_posts/*.md`. `guide_topic:` puts them in a section on `/guides/`; `products:` (ASIN list) shows the parts and links back from each product.
- `/v/<name>/` shows a guide at a YouTube video's own address (the one in its QR code), so visits, Amazon clicks and sales can be told apart by video. All in `_data/video_pages.yml`.
- `/go/youtube/` is the project list our YouTube channel links to, with its own search. A guide with `project:` in its front matter gets a card. It's kept out of Google and the site search.
- Guides can use `series:` for series navigation and `tags:` for `/tags/` topic browsing.
- Product pages can use `related: [ASIN, ...]` to show "Pairs well with" recommendations.
- Pagefind search is generated during the GitHub Pages workflow and appears on `/shop/` and `/search/`.
- A monthly workflow drafts a catalogue digest PR from price and stock data.

## Local Build

```powershell
pip install -r requirements.txt
python scripts/build_catalog.py
python scripts/validate_products.py
bundle exec jekyll build
```
