#!/usr/bin/env python3
"""
sync_products.py: updates _products/ from _data/amazon_feed.json.

The owner's Raspberry Pi reads Amazon every 3 hours and pushes that file
(website_feed.py in the Amazon repo); the push starts this script through
.github/workflows/sync-products.yml. Nothing here talks to Amazon, so the
site needs no Amazon keys.

  1. Updates price, stock, pictures and text of every product that has a page.
  2. Adds a page (or a variant) for a new product.
  3. Marks a product Amazon no longer lists as out of stock.

Run locally:  python scripts/sync_products.py
"""

import json
import os
import re
import sys
import logging
import subprocess
import unicodedata
from pathlib import Path


import yaml

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

def amazon_product_url(asin: str) -> str:
    """Builds the plain Amazon product URL for an ASIN."""
    return f"https://www.amazon.co.uk/dp/{asin}"

# _products/ directory (two levels up from this script)
PRODUCTS_DIR = Path(__file__).resolve().parent.parent / "_products"
ROOT_DIR = PRODUCTS_DIR.parent
DATA_DIR = ROOT_DIR / "_data"
FEED_PATH = DATA_DIR / "amazon_feed.json"  # written by the Pi
SYNC_PATH = DATA_DIR / "sync.json"  # when Amazon last answered, shown as "Updated"

# ---------------------------------------------------------------------------
# Category keyword mapping
# Checked in order — first match wins; falls back to "diy-components".
# ---------------------------------------------------------------------------
def load_category_config() -> tuple[list[tuple[str, list[str]]], str]:
    config_path = DATA_DIR / "categories.yml"
    fallback = "electrical-components"
    if not config_path.exists():
        return [], fallback

    categories = yaml.safe_load(config_path.read_text(encoding="utf-8")) or []
    rules: list[tuple[str, list[str]]] = []
    default_category = fallback
    for category in categories:
        category_id = str(category.get("id", "")).strip()
        if not category_id:
            continue
        if category.get("default"):
            default_category = category_id
        keywords = [str(keyword).lower() for keyword in category.get("keywords", [])]
        if keywords:
            rules.append((category_id, keywords))
    return rules, default_category


CATEGORY_RULES, DEFAULT_CATEGORY = load_category_config()


def load_feed() -> dict:
    """The Pi's file. An empty one would mark everything out of stock, so stop."""
    feed = json.loads(FEED_PATH.read_text(encoding="utf-8"))
    if not feed.get("products"):
        log.error("%s has no products, nothing updated.", FEED_PATH.name)
        sys.exit(1)
    return feed


# ===========================================================================
# Step 2 — Slug and category helpers
# ===========================================================================

def make_slug(title: str) -> str:
    """
    Converts a product title into a URL-safe file slug.
    e.g. "ESP32 WROOM-32 Dev Board (Wi-Fi)" → "esp32-wroom-32-dev-board-wi-fi"
    """
    title = unicodedata.normalize("NFKD", title)
    title = title.encode("ascii", "ignore").decode("ascii")
    title = title.lower()
    title = re.sub(r"[^a-z0-9]+", "-", title)
    title = re.sub(r"-{2,}", "-", title).strip("-")
    if len(title) > 80:
        title = title[:80].rsplit("-", 1)[0]
    return title


def assign_category(title: str) -> str:
    """
    Returns a category string based on keyword matches in the product title.
    Falls back to DEFAULT_CATEGORY if no keywords match.
    """
    lower = title.lower()
    for category, keywords in CATEGORY_RULES:
        if any(kw in lower for kw in keywords):
            return category
    return DEFAULT_CATEGORY


# ===========================================================================
# Step 3 — Parse and index existing .md files
# ===========================================================================

def parse_front_matter(text: str) -> tuple[str, str, str]:
    """
    Splits a Jekyll markdown file into (full_match, front_matter_raw, body).
    Returns ("", "", text) if no front matter delimiters are found.
    We keep the raw FM string to avoid a full YAML round-trip that would strip
    comments and reorder keys.
    """
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not m:
        return "", "", text
    return m.group(0), m.group(1), m.group(2)


def load_product_files() -> dict[str, dict]:
    """
    Reads every .md in _products/ and builds an ASIN → file lookup:
      {
        "B0DJPZHZ1X": {
            "path":          Path("_products/esp32-wroom-32.md"),
            "type":          "single" | "variant",
            "variant_index": None | int,
        },
        ...
      }

    Two-pass approach:
      Pass 1 — index all consolidated variant files (variants: block with
               indented  asin:  entries).
      Pass 2 — index single-asin files, but delete any whose ASIN is already
               covered by a consolidated variant file (they are duplicates
               created by a previous script run).
    """
    index: dict[str, dict] = {}
    single_files: list[tuple[Path, str]] = []

    for md_path in sorted(PRODUCTS_DIR.glob("*.md")):
        text = md_path.read_text(encoding="utf-8")
        _, fm_raw, _ = parse_front_matter(text)
        if not fm_raw:
            continue

        # Single top-level  asin: B0XXXXXXXX  (no leading spaces)
        single = re.search(r"^asin:\s*[\"']?([A-Z0-9]{10})[\"']?", fm_raw, re.MULTILINE)
        if single:
            single_files.append((md_path, single.group(1)))
            continue

        # Variant files: asin: appears indented under a variants: block.
        # Supports both  "- label: ...\n    asin: ..."  and  "- asin: ..."  formats.
        variant_asins = re.findall(
            r"^\s{2,}asin:\s*[\"']?([A-Z0-9]{10})[\"']?",
            fm_raw,
            re.MULTILINE,
        )
        for i, asin in enumerate(variant_asins):
            index[asin] = {"path": md_path, "type": "variant", "variant_index": i}

    # Pass 2: index single files; delete duplicates already covered by a variant file.
    deleted = 0
    for md_path, asin in single_files:
        if asin in index:
            md_path.unlink()
            log.info(
                "Deleted duplicate file %s (ASIN %s is a variant in %s)",
                md_path.name, asin, index[asin]["path"].name,
            )
            deleted += 1
        else:
            index[asin] = {"path": md_path, "type": "single", "variant_index": None}

    if deleted:
        log.info("Cleaned up %d duplicate single-product files.", deleted)

    log.info(
        "Indexed %d ASINs across %d product files.",
        len(index),
        len({v["path"] for v in index.values()}),
    )
    return index


# ===========================================================================
# Step 4 — In-place front matter surgery (update existing files)
# ===========================================================================

def update_price_in_fm(fm_raw: str, new_price: str, variant_index: int | None) -> str:
    """Updates the price field in the raw front matter string."""
    if variant_index is None:
        return re.sub(
            r'^(price:\s*)["\']?[^"\'#\n]*["\']?',
            f'price: "{new_price}"',
            fm_raw,
            count=1,
            flags=re.MULTILINE,
        )
    else:
        # Price inside the Nth variant block (indented 4 spaces)
        variant_blocks = list(re.finditer(
            r"(  - (?:label|asin):.*?)(?=\n  - (?:label|asin):|\Z)",
            fm_raw,
            re.DOTALL,
        ))
        if variant_index >= len(variant_blocks):
            return fm_raw
        bm = variant_blocks[variant_index]
        new_block = re.sub(
            r'(    price:\s*)["\']?[^"\'#\n]*["\']?',
            f'    price: "{new_price}"',
            bm.group(0),
            count=1,
            flags=re.MULTILINE,
        )
        return fm_raw[: bm.start()] + new_block + fm_raw[bm.end():]


def update_stock_in_fm(fm_raw: str, stock: str, variant_index: int | None) -> str:
    """Updates (or inserts) the stock field in the raw front matter string."""
    if variant_index is None:
        if re.search(r'^stock:', fm_raw, re.MULTILINE):
            return re.sub(
                r'^(stock:\s*)\w*',
                f'stock: {stock}',
                fm_raw, count=1, flags=re.MULTILINE,
            )
        # Insert after price: line
        return re.sub(
            r'^(price:.*)',
            rf'\1\nstock: {stock}',
            fm_raw, count=1, flags=re.MULTILINE,
        )
    else:
        variant_blocks = list(re.finditer(
            r"(  - (?:label|asin):.*?)(?=\n  - (?:label|asin):|\Z)",
            fm_raw, re.DOTALL,
        ))
        if variant_index >= len(variant_blocks):
            return fm_raw
        bm = variant_blocks[variant_index]
        block = bm.group(0)
        if re.search(r'^\s{4}stock:', block, re.MULTILINE):
            new_block = re.sub(
                r'(    stock:\s*)\w*',
                f'    stock: {stock}',
                block, count=1, flags=re.MULTILINE,
            )
        else:
            new_block = block.rstrip() + f'\n    stock: {stock}'
        return fm_raw[: bm.start()] + new_block + fm_raw[bm.end():]


def update_url_in_fm(fm_raw: str, asin: str, variant_index: int | None) -> str:
    """Ensures the Amazon product URL uses the plain /dp/ASIN format."""
    url = amazon_product_url(asin)
    if variant_index is None:
        return re.sub(
            r'^(amazon_url:\s*)["\']?[^\'"#\n]*["\']?',
            f'amazon_url: "{url}"',
            fm_raw,
            count=1,
            flags=re.MULTILINE,
        )
    else:
        variant_blocks = list(re.finditer(
            r"(  - (?:label|asin):.*?)(?=\n  - (?:label|asin):|\Z)",
            fm_raw,
            re.DOTALL,
        ))
        if variant_index >= len(variant_blocks):
            return fm_raw
        bm = variant_blocks[variant_index]
        new_block = re.sub(
            r'(    url:\s*)["\']?[^\'"#\n]*["\']?',
            f'    url: "{url}"',
            bm.group(0),
            count=1,
            flags=re.MULTILINE,
        )
        return fm_raw[: bm.start()] + new_block + fm_raw[bm.end():]


def fix_main_image_if_local(fm_raw: str, image_url: str) -> str:
    """
    For variant product files: if the top-level image: field is a local path
    (not an http URL), replace it with image_url pulled from a variant.
    Safe to call on every variant pass — once the field is an http URL it won't
    be touched again.
    """
    m = re.search(r'^image:\s*["\']?(.*?)["\']?\s*(?:#[^\n]*)?$', fm_raw, re.MULTILINE)
    if m:
        current = m.group(1).strip()
        if current.startswith("http"):
            return fm_raw  # already a live URL — leave it alone
    return re.sub(
        r'^(image:\s*)["\']?[^"\'#\n]*["\']?(\s*#[^\n]*)?',
        f'image: "{image_url}"',
        fm_raw,
        count=1,
        flags=re.MULTILINE,
    )


def update_image_in_fm(fm_raw: str, image_url: str, variant_index: int | None) -> str:
    """Updates (or inserts) the image field in the raw front matter string."""
    if variant_index is None:
        # Single product: replace top-level image: value, preserving any trailing comment
        return re.sub(
            r'^(image:\s*)["\']?[^"\'#\n]*["\']?(\s*#[^\n]*)?',
            f'image: "{image_url}"',
            fm_raw,
            count=1,
            flags=re.MULTILINE,
        )
    else:
        # Variant: add or update image: in the Nth variant block
        variant_blocks = list(re.finditer(
            r"(  - (?:label|asin):.*?)(?=\n  - (?:label|asin):|\Z)",
            fm_raw,
            re.DOTALL,
        ))
        if variant_index >= len(variant_blocks):
            return fm_raw
        bm = variant_blocks[variant_index]
        block = bm.group(0)
        if re.search(r'^\s{4}image:', block, re.MULTILINE):
            new_block = re.sub(
                r'(    image:\s*)["\']?[^"\'#\n]*["\']?(\s*#[^\n]*)?',
                f'    image: "{image_url}"',
                block,
                count=1,
                flags=re.MULTILINE,
            )
        else:
            new_block = block.rstrip() + f'\n    image: "{image_url}"'
        return fm_raw[: bm.start()] + new_block + fm_raw[bm.end():]


def update_images_list_in_fm(fm_raw: str, image_urls: list[str]) -> str:
    """
    Updates (or inserts) the top-level images: list in front matter.
    This is a page-level field used by the product image carousel —
    it is not per-variant.
    """
    if not image_urls:
        return fm_raw
    yaml_lines = "images:\n" + "".join(f'  - "{u}"\n' for u in image_urls)
    yaml_block = yaml_lines.rstrip("\n")

    # Replace existing multi-line images: block
    existing = re.search(r"^images:(?:\n  - [^\n]+)+", fm_raw, re.MULTILINE)
    if existing:
        return fm_raw[: existing.start()] + yaml_block + fm_raw[existing.end():]

    # Replace simple  images: []  or  images: ""  on one line
    existing_simple = re.search(r"^images:.*$", fm_raw, re.MULTILINE)
    if existing_simple:
        return fm_raw[: existing_simple.start()] + yaml_block + fm_raw[existing_simple.end():]

    # Insert after the top-level image: line
    return re.sub(
        r"^(image:.*)",
        rf"\1\n{yaml_block}",
        fm_raw, count=1, flags=re.MULTILINE,
    )


def write_updated_file(md_path: Path, fm_raw: str, body: str) -> None:
    """Writes the reconstructed markdown file back to disk."""
    md_path.write_text(f"---\n{fm_raw}\n---\n{body}", encoding="utf-8")


def run_foundation_data_steps() -> None:
    """Regenerate public data files and fail the sync if validation fails."""
    steps = [
        ("validation", [sys.executable, "scripts/validate_products.py"]),
        ("catalog", [sys.executable, "scripts/build_catalog.py", "--append-history"]),
    ]
    for label, command in steps:
        log.info("Running %s data step ...", label)
        subprocess.run(command, cwd=ROOT_DIR, check=True)


# ===========================================================================
# Step 5 — Create a new product file for an unmatched ASIN
# ===========================================================================

def _yaml_str(value: str) -> str:
    """Wraps a value in double quotes, escaping any embedded double quotes."""
    return '"' + value.replace('"', '\\"') + '"'


def _extract_variant_label(title: str) -> str:
    """
    Extracts a short variant label from an Amazon title.
    Amazon typically appends the variant info in trailing parentheses,
    e.g. "(2M)", "(3)", "(0.5mm Diameter, 30g)".
    Falls back to the first 40 characters of the title.
    """
    m = re.search(r'\(([^)]+)\)\s*$', title)
    if m:
        return m.group(1)
    return title[:40].strip()


def _find_likely_parent(new_slug: str, asin_index: dict) -> Path | None:
    """
    Returns the path of an existing variant (or single) file whose slug shares
    at least 30 characters of common prefix with new_slug.
    Checks variant files first, then single-product files.
    """
    MIN_COMMON = 30
    variant_paths = {e["path"] for e in asin_index.values() if e["type"] == "variant"}
    single_paths  = {e["path"] for e in asin_index.values() if e["type"] == "single"}

    for md_path in sorted(variant_paths | single_paths):
        common = len(os.path.commonprefix([new_slug, md_path.stem]))
        if common >= MIN_COMMON:
            return md_path
    return None


def auto_add_variant(md_path: Path, asin: str, title: str,
                     price: str | None, image_url: str, stock: str) -> bool:
    """
    Appends a new variant to an existing product file.

    - If the file already has a variants: block, the new entry is appended.
    - If it is a single-product file, it is converted to variant format:
        the existing top-level asin/amazon_url/stock fields are moved into
        a variants: block as the first entry, and the new ASIN becomes the
        second entry.

    Returns True on success, False if the file could not be parsed.
    """
    text = md_path.read_text(encoding="utf-8")
    _, fm_raw, body = parse_front_matter(text)
    if not fm_raw:
        return False

    url       = amazon_product_url(asin)
    label     = _extract_variant_label(title)
    price_val = price or ""

    new_entry = (
        f'  - label: "{label}"\n'
        f'    asin: "{asin}"\n'
        f'    price: "{price_val}"\n'
        f'    url: "{url}"\n'
        f'    image: "{image_url}"\n'
        f'    stock: {stock}'
    )

    # ── Case 1: variants: block already exists — just append ──────────────
    if re.search(r'^variants:', fm_raw, re.MULTILINE):
        new_fm = fm_raw + '\n' + new_entry
        write_updated_file(md_path, new_fm, body)
        return True

    # ── Case 2: single-product file — convert to variant format ───────────
    def _get(pattern):
        m = re.search(pattern, fm_raw, re.MULTILINE)
        return m.group(1).strip() if m else ""

    existing_title  = _get(r'^title:\s*["\']?(.*?)["\']?\s*(?:#[^\n]*)?$')
    existing_asin   = _get(r'^asin:\s*["\']?([A-Z0-9]{10})["\']?')
    existing_price  = _get(r'^price:\s*["\']?([^"\'#\n]*)["\']?')
    existing_image  = _get(r'^image:\s*["\']?([^"\'#\n]*)["\']?')
    existing_url    = _get(r'^amazon_url:\s*["\']?([^"\'#\n]*)["\']?') \
                      or amazon_product_url(existing_asin)
    existing_stock_m = re.search(r'^stock:\s*(\w+)', fm_raw, re.MULTILINE)
    existing_stock  = existing_stock_m.group(1) if existing_stock_m else 'out'
    existing_label  = _extract_variant_label(existing_title)

    first_entry = (
        f'  - label: "{existing_label}"\n'
        f'    asin: "{existing_asin}"\n'
        f'    price: "{existing_price}"\n'
        f'    url: "{existing_url}"\n'
        f'    image: "{existing_image}"\n'
        f'    stock: {existing_stock}'
    )

    # Remove single-product-only top-level fields
    new_fm = re.sub(r'^asin:.*\n',       '', fm_raw,  flags=re.MULTILINE)
    new_fm = re.sub(r'^amazon_url:.*\n', '', new_fm,  flags=re.MULTILINE)
    new_fm = re.sub(r'^stock:.*\n',      '', new_fm,  flags=re.MULTILINE)

    # Update top-level price to "From £X.XX"
    try:
        ep = float(re.sub(r'[^\d.]', '', existing_price))
        np = float(re.sub(r'[^\d.]', '', price_val))
        sym = '£' if '£' in existing_price else ''
        from_price = f'From {sym}{min(ep, np):.2f}'
    except (ValueError, TypeError):
        from_price = existing_price
    new_fm = re.sub(
        r'^(price:\s*)["\']?[^"\'#\n]*["\']?',
        f'price: "{from_price}"',
        new_fm, count=1, flags=re.MULTILINE,
    )

    new_fm = new_fm.rstrip() + f'\nvariants:\n{first_entry}\n{new_entry}'
    write_updated_file(md_path, new_fm, body)
    return True


def _first_sentences(text: str, limit: int = 155) -> str:
    """The opening sentences that fit in `limit` characters: a new product's
    Google description, until someone writes a better one."""
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()
    out = ""
    for sentence in re.split(r"(?<=[.!?]) ", text):
        if len(out) + len(sentence) + 1 > limit:
            break
        out = f"{out} {sentence}".strip()
    return out or (text[:limit].rsplit(" ", 1)[0] if text else "")


def _short_title(title: str, limit: int = 48) -> str:
    """The first comma-separated parts of an Amazon title that fit in `limit`
    characters, so Google shows a new product's whole name."""
    parts = title.split(", ")
    out = parts[0]
    for part in parts[1:]:
        if len(out) + len(part) + 2 > limit:
            break
        out = f"{out}, {part}"
    return out


def create_product_file(asin: str, title: str, price: str | None, image_url: str = "", extra_images: list | None = None, description: str = "", stock: str = "out") -> Path | None:
    """
    Generates a new _products/{slug}.md from the standard template.
    Title, price, and image URL come directly from the listings API response.

    Returns the Path of the created file, or None if the slug is empty or
    a file with that name already exists (safety guard).
    """
    slug = make_slug(title)
    if not slug:
        log.warning("Could not generate slug for ASIN %s (title: %r)", asin, title)
        return None

    md_path = PRODUCTS_DIR / f"{slug}.md"
    if md_path.exists():
        log.warning(
            "File %s already exists and was not matched as a variant parent — "
            "ASIN %s (%r) was not added. Check manually.",
            md_path.name, asin, title,
        )
        return None

    category   = assign_category(title)
    price_str  = price or ""
    amazon_url = amazon_product_url(asin)

    images_yaml = ""
    if extra_images:
        lines = "\n".join(f'  - "{u}"' for u in extra_images)
        images_yaml = f"\nimages:\n{lines}"

    body = description.strip() + "\n" if description else "\n"

    content = f"""\
---
layout: product
title: {_yaml_str(_short_title(title))}
description: {_yaml_str(_first_sentences(description))}
category: "{category}"
price: "{price_str}"
stock: {stock}
amazon_url: "{amazon_url}"
asin: "{asin}"
image: "{image_url}"{images_yaml}
featured: false
badge: ""
tags: []
---
{body}"""
    md_path.write_text(content, encoding="utf-8")
    return md_path


# ===========================================================================
# Main
# ===========================================================================

def main():
    feed       = load_feed()
    asin_index = load_product_files()
    seen: set[str] = set()

    checked  = 0
    updated  = 0
    created  = 0
    no_price = 0
    skipped  = 0

    for listing in feed["products"]:
        asin        = listing["asin"]
        price       = f"£{listing['price']:.2f}" if listing["price"] is not None else None
        title       = listing["title"]
        image_url   = listing["image"]
        extra_imgs  = listing["images"]
        description = listing["description"]
        stock       = listing["stock"]  # in, low or out

        seen.add(asin)
        checked += 1

        # ----------------------------------------------------------------
        # Case A — existing .md file found: update price and image
        # ----------------------------------------------------------------
        if asin in asin_index:
            if price is None and not image_url:
                log.debug("No price or image for %s — skipping update.", asin)
                no_price += 1
                continue

            entry   = asin_index[asin]
            md_path = entry["path"]
            v_idx   = entry["variant_index"]

            original = md_path.read_text(encoding="utf-8")
            _, fm_raw, body = parse_front_matter(original)
            if not fm_raw:
                log.warning("Could not parse front matter in %s", md_path.name)
                skipped += 1
                continue

            modified_fm   = fm_raw
            modified_body = body
            if price:
                modified_fm = update_price_in_fm(modified_fm, price, v_idx)
            if image_url:
                modified_fm = update_image_in_fm(modified_fm, image_url, v_idx)
                if v_idx is not None:
                    modified_fm = fix_main_image_if_local(modified_fm, image_url)
            modified_fm = update_url_in_fm(modified_fm, asin, v_idx)
            modified_fm = update_stock_in_fm(modified_fm, stock, v_idx)

            # Images list and body description are page-level (not per-variant).
            # For variant files only update on the first variant (index 0) to
            # avoid overwriting with a different variant's content.
            if v_idx is None or v_idx == 0:
                if extra_imgs:
                    modified_fm = update_images_list_in_fm(modified_fm, extra_imgs)
                if description and not re.search(r"^keep_text: true", fm_raw, re.MULTILINE):
                    modified_body = description.strip() + "\n"

            if modified_fm == fm_raw and modified_body == body:
                log.info("No change: %s  (ASIN %s)", md_path.name, asin)
                continue

            write_updated_file(md_path, modified_fm, modified_body)
            log.info("Updated  %s  (ASIN %s)  price=%s", md_path.name, asin, price)
            updated += 1

        # ----------------------------------------------------------------
        # Case B — no matching .md file: auto-add variant or create new
        # ----------------------------------------------------------------
        else:
            if not title:  # a brand-new listing: Amazon fills its title in later
                log.warning("ASIN %s has no title yet: waiting for the next sync", asin)
                skipped += 1
                continue
            new_slug     = make_slug(title)
            exact_path   = PRODUCTS_DIR / f"{new_slug}.md"
            parent_path  = exact_path if exact_path.exists() else _find_likely_parent(new_slug, asin_index)

            if parent_path:
                label = _extract_variant_label(title)
                if auto_add_variant(parent_path, asin, title, price or "", image_url, stock):
                    log.info(
                        "Auto-added variant %r to %s  (ASIN %s  price=%s)",
                        label, parent_path.name, asin, price or "—",
                    )
                    updated += 1
                else:
                    log.warning(
                        "Could not auto-add ASIN %s to %s — front matter unparseable",
                        asin, parent_path.name,
                    )
                    skipped += 1
                continue

            new_file = create_product_file(asin, title, price, image_url, extra_imgs, description, stock)
            if new_file:
                log.info("Created  %s  (ASIN %s)  price=%s", new_file.name, asin, price or "—")
                created += 1
            else:
                log.warning(
                    "Skipped ASIN %s (%r) — slug %r already exists but could not be matched",
                    asin, title, new_slug,
                )
                skipped += 1

    # A product Amazon no longer lists can't be bought.
    for asin, entry in load_product_files().items():
        if asin not in seen:
            _, fm_raw, body = parse_front_matter(entry["path"].read_text(encoding="utf-8"))
            new_fm = update_stock_in_fm(fm_raw, "out", entry["variant_index"])
            if new_fm != fm_raw:
                write_updated_file(entry["path"], new_fm, body)

    SYNC_PATH.write_text(json.dumps({key: feed[key] for key in (
        "synced_at", "best_sellers", "bought_together", "offers", "coming_back")}, indent=2) + "\n", encoding="utf-8")

    run_foundation_data_steps()

    # ----------------------------------------------------------------
    # Summary
    # ----------------------------------------------------------------
    print("\n" + "=" * 62)
    print(f"  Unique ASINs checked      : {checked}")
    print(f"  Existing files updated    : {updated}")
    print(f"  New files created         : {created}")
    print(f"  Skipped (no price data)   : {no_price}")
    print(f"  Skipped (other)           : {skipped}")
    if no_price:
        print("\n  Tip: ASINs with no price have no active B2C offer in the")
        print("  Listings API. Check these in Seller Central.")
    print("=" * 62)


if __name__ == "__main__":
    main()
