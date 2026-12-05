"""Import real photos for collections and style cards.

Usage (from the house-design-hub folder):

    python tools/import_photos.py path/to/your/folder

The folder must hold photos saved with the exact names from the photo list:

* 27 collection names, e.g. ``village-house-design.jpg``,
  ``modern-house-design.jpg``, ``30x40-house-design.jpg`` — one per
  collection page (see ``core/topics.py`` TOPICS slugs). The one exception
  is ``house-design-plan.jpg``: keep the file already in
  ``static/img/collections/`` — it is the site's own floor-plan picture.
* 15 style-card names, e.g. ``modern.jpg``, ``villa.jpg``,
  ``compact.jpg`` — one per style in the "Explore architectural styles"
  section (see ``core/planner.py`` STYLES keys).

For each recognised photo this tool:

1. centre-crops it to 16:10 (wide photos work best; very tall photos
   get cropped, so choose landscape shots where the whole house is
   visible),
2. shrinks it to at most 1200 px wide (never upscales a smaller photo),
3. converts it to WebP (quality 82 by default),
4. strips camera / location data — the output file carries no EXIF,
   GPS or other metadata,

and saves it as ``static/img/collections/<collection-slug>.webp``.

A photo saved under a collection slug replaces the site's own 3D render
of the same name automatically (see ``collection_photo()`` in
``app.py``): until a photo exists the 3D render is shown, so nothing is
ever blank. Style-card files are converted to the same collection slugs
(see STYLE_PHOTOS below), so a style card and its collection share one
photo file.

Only use photos you may use: your own photos or renders, or photos from
Unsplash, Pexels or Pixabay under a free licence that allows commercial
use (read the licence on each photo). Do NOT use pictures from Google
Images, Pinterest, Instagram or other companies' websites. Record every
photo's source and licence in ``docs/PHOTO-SOURCES.md``.

Options:

    --out DIR       destination folder (default: static/img/collections)
    --width PX      max output width (default: 1200)
    --quality N     WebP quality 1-100 (default: 82)
    --dry-run       list what would be imported, without writing files
"""

import argparse
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(ROOT, "static", "img", "collections")

# Collection slugs, exactly as in core/topics.py TOPICS.
COLLECTIONS = [
    "village-house-design", "low-cost-village-house-design",
    "single-floor-house-design", "assam-type-house-design",
    "duplex-house-design", "modern-house-design", "small-house-design",
    "minimalist-house-design", "passive-house-design", "3d-house-design",
    "house-design-plan", "farmhouse-design", "villa-design",
    "bungalow-design", "mansion-design", "traditional-house-design",
    "contemporary-house-design", "2-bhk-house-design", "3-bhk-house-design",
    "4-bhk-house-design", "20x30-house-design", "30x40-house-design",
    "30x50-house-design", "north-facing-house-design",
    "east-facing-house-design", "south-facing-house-design",
    "west-facing-house-design",
]

# Style-card file names (without extension) -> collection slug.
# "compact" and "loft" have no dedicated collection: both use the
# small-house exterior, the closest match (the small-house collection
# already covers compact and loft styles in its filter).
STYLE_PHOTOS = {
    "assam": "assam-type-house-design",
    "bungalow": "bungalow-design",
    "compact": "small-house-design",
    "contemporary": "contemporary-house-design",
    "duplex": "duplex-house-design",
    "farmhouse": "farmhouse-design",
    "loft": "small-house-design",
    "lowcost": "low-cost-village-house-design",
    "mansion": "mansion-design",
    "minimalist": "minimalist-house-design",
    "modern": "modern-house-design",
    "passive": "passive-house-design",
    "traditional": "traditional-house-design",
    "villa": "villa-design",
    "village": "village-house-design",
}

KNOWN = {name: name for name in COLLECTIONS}
KNOWN.update(STYLE_PHOTOS)

INPUT_EXTS = (".jpg", ".jpeg", ".png", ".webp")
ASPECT_W, ASPECT_H = 16, 10


def crop_16_10(img, max_width):
    """Centre-crop to 16:10, then shrink to at most max_width (no upscale)."""
    w, h = img.size
    target = ASPECT_W / ASPECT_H
    if w / h > target:  # too wide: trim the sides
        new_w = int(h * target)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    else:  # too tall: trim top and bottom
        new_h = int(w / target)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))
    if img.size[0] > max_width:
        img = img.resize((max_width, int(max_width / target)), Image.LANCZOS)
    return img


def import_folder(folder, out_dir, max_width, quality, dry_run):
    if not os.path.isdir(folder):
        print(f"error: no such folder: {folder}", file=sys.stderr)
        return 1
    files = sorted(f for f in os.listdir(folder)
                   if f.lower().endswith(INPUT_EXTS))
    if not files:
        print(f"error: no .jpg/.png/.webp photos in {folder}", file=sys.stderr)
        return 1

    imported, skipped, failed = [], [], []
    for fname in files:
        stem = os.path.splitext(fname)[0]
        slug = KNOWN.get(stem)
        if not slug:
            skipped.append((fname, "name not in the photo list"))
            continue
        src = os.path.join(folder, fname)
        dest = os.path.join(out_dir, slug + ".webp")
        if dry_run:
            imported.append((fname, dest, "would import"))
            continue
        try:
            with Image.open(src) as img:
                # Convert to RGB and re-save without EXIF/ICC: the output
                # carries no camera, GPS or other metadata.
                img = img.convert("RGB")
                img = crop_16_10(img, max_width)
                os.makedirs(out_dir, exist_ok=True)
                img.save(dest, "WEBP", quality=quality, method=6)
            imported.append((fname, dest, f"{img.size[0]}x{img.size[1]}"))
        except Exception as exc:  # unreadable / corrupt file: report, keep going
            failed.append((fname, str(exc)))

    for fname, dest, note in imported:
        print(f"OK   {fname} -> {os.path.relpath(dest, ROOT)} ({note})")
    for fname, why in skipped:
        print(f"SKIP {fname} ({why})")
    for fname, why in failed:
        print(f"FAIL {fname} ({why})", file=sys.stderr)
    print(f"\nimported {len(imported)}, skipped {len(skipped)}, "
          f"failed {len(failed)}")
    if not dry_run and imported:
        print("Done. The site uses these files automatically — a photo "
              "replaces the 3D render of the same name. Remember to record "
              "each photo's source and licence in docs/PHOTO-SOURCES.md.")
    return 0 if not failed else 1


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Import real photos for collections and style cards.")
    parser.add_argument("folder", help="folder holding the named photos")
    parser.add_argument("--out", default=DEFAULT_OUT,
                        help="destination folder (default: %(default)s)")
    parser.add_argument("--width", type=int, default=1200,
                        help="max output width in px (default: %(default)s)")
    parser.add_argument("--quality", type=int, default=82,
                        help="WebP quality 1-100 (default: %(default)s)")
    parser.add_argument("--dry-run", action="store_true",
                        help="list what would be imported, write nothing")
    args = parser.parse_args(argv)
    if not 1 <= args.quality <= 100:
        parser.error("--quality must be 1-100")
    return import_folder(args.folder, args.out, args.width,
                         args.quality, args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
