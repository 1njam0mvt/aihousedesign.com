"""Render one original 3D-builder image per collection into static/img/collections/<slug>.webp.

Needs the dev server running (python app.py) and Playwright. Re-run to refresh:  python tools/gen_collection_images.py
These are the site's own 3D renders, not photos. To use a real (licensed) photo for a collection, just drop a file named
<slug>.webp / .jpg / .png into static/img/collections/ and it replaces the render automatically.
"""
import base64
import json
import os
import random
import re
import shutil
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "static", "img", "collections")
BASE = os.getenv("SITE", "http://127.0.0.1:5000")

LAYOUTS = [  # cols, rows, cut, partitions
    (6, 5, None, [(4, 0, 4, 2), (4, 2, 5, 2)]),
    (8, 6, None, [(4, 0, 4, 2), (4, 3, 4, 6), (6, 0, 6, 2)]),
    (10, 7, None, [(5, 0, 5, 3), (5, 4, 5, 7), (0, 3, 3, 3), (4, 3, 5, 3)]),
    (12, 8, None, [(4, 0, 4, 3), (4, 4, 4, 8), (0, 3, 2, 3), (3, 3, 4, 3), (8, 0, 8, 3), (8, 4, 8, 8), (8, 4, 10, 4), (11, 4, 12, 4)]),
    (10, 9, (6, 5, 4, 4), [(6, 0, 6, 2), (6, 3, 6, 5)]),
    (12, 10, (4, 3, 4, 4), [(4, 0, 4, 3), (8, 0, 8, 3)]),
    (14, 10, None, [(5, 0, 5, 4), (5, 5, 5, 10), (9, 0, 9, 3), (9, 4, 9, 10), (0, 4, 4, 4), (10, 5, 14, 5)]),
]
JS = open(os.path.join(ROOT, "static", "js", "builder.js"), encoding="utf-8").read()
DIM = {m.group(1): (int(m.group(2)), int(m.group(3)), bool(m.group(4))) for m in re.finditer(r"\{ id: '(\w+)', n: '[^']+', cat: '\w+', w: (\d+), d: (\d+), p: \d+,( flat: true,)?", JS)}

THEMES = {
    "living": ["sofa3", "rug", "coffee", "arm", "tvunit", "plant", "lamp", "shelf"],
    "kitchen": ["counter", "fridge", "range", "island", "dine4", "side"],
    "bed": ["kbed", "nstand", "ward", "dresser", "desk", "sbed"],
    "bath": ["tub", "vanity", "wc", "washer"],
}

# slug: layout, boundary, wall colour, floor(type, idx), roof(style, colour), show roof (opaque?), facade, sea, furniture themes
S = {
    "village-house-design": (1, 6, 5, ("wood", 3), (1, 0), "solid", 0, False, ["bed", "living"]),
    "low-cost-village-house-design": (0, 5, 13, ("wood", 0), (3, 4), "solid", 6, False, ["bed", "kitchen"]),
    "single-floor-house-design": (3, 3, 0, ("marble", 0), (0, 5), "solid", 1, False, ["living", "bed", "kitchen"]),
    "assam-type-house-design": (2, 15, 2, ("wood", 5), (1, 3), "solid", 5, False, ["bed", "living"]),
    "duplex-house-design": (6, 1, 1, ("marble", 2), (2, 1), "ghost", 4, False, ["living", "kitchen", "bed"]),
    "modern-house-design": (3, 9, 0, ("marble", 4), (4, 2), "solid", 1, False, ["living", "bed"]),
    "small-house-design": (0, 10, 4, ("wood", 0), (3, 5), "solid", 0, False, ["bed", "kitchen"]),
    "minimalist-house-design": (2, 3, 0, ("marble", 0), (0, 5), "solid", 1, False, ["living", "bed"]),
    "passive-house-design": (4, 10, 2, ("wood", 3), (3, 3), "solid", 5, False, ["living", "kitchen"]),
    "3d-house-design": (2, 10, 0, ("wood", 0), (1, 0), "none", 0, False, ["living", "bed", "kitchen"]),
    "farmhouse-design": (6, 5, 5, ("wood", 2), (1, 0), "solid", 2, False, ["living", "kitchen", "bed"]),
    "villa-design": (6, 14, 0, ("marble", 1), (2, 2), "ghost", 1, True, ["living", "bed", "kitchen"]),
    "bungalow-design": (3, 0, 5, ("wood", 0), (2, 0), "solid", 7, False, ["living", "bed"]),
    "mansion-design": (6, 8, 0, ("marble", 4), (2, 1), "ghost", 3, False, ["living", "kitchen", "bed"]),
    "traditional-house-design": (5, 13, 6, ("wood", 4), (2, 0), "solid", 7, False, ["living", "bed"]),
    "contemporary-house-design": (4, 12, 11, ("marble", 1), (0, 2), "solid", 6, False, ["living", "bed"]),
    "2-bhk-house-design": (2, 0, 3, ("marble", 5), (1, 0), "none", 0, False, ["living", "bed", "kitchen"]),
    "3-bhk-house-design": (3, 7, 7, ("wood", 1), (1, 1), "none", 1, False, ["living", "bed", "kitchen"]),
    "4-bhk-house-design": (6, 1, 1, ("marble", 3), (1, 1), "none", 2, False, ["living", "bed", "kitchen"]),
    "20x30-house-design": (1, 11, 12, ("wood", 5), (3, 1), "none", 0, False, ["bed", "living", "kitchen"]),
    "30x40-house-design": (2, 2, 15, ("marble", 0), (1, 0), "none", 2, False, ["living", "bed", "kitchen"]),
    "30x50-house-design": (3, 4, 4, ("wood", 0), (0, 1), "none", 1, False, ["living", "bed", "kitchen"]),
    "north-facing-house-design": (3, 7, 8, ("marble", 0), (1, 1), "ghost", 4, False, ["living", "bed"]),
    "east-facing-house-design": (2, 6, 5, ("wood", 5), (1, 0), "solid", 0, True, ["living", "bed"]),
    "south-facing-house-design": (4, 10, 9, ("wood", 3), (3, 3), "solid", 5, False, ["living", "kitchen"]),
    "west-facing-house-design": (2, 12, 14, ("marble", 2), (2, 1), "ghost", 3, True, ["living", "bed"]),
}


def furnish(layout, themes, seed):
    cols, rows, cut, parts = LAYOUTS[layout]
    rnd = random.Random(seed)
    placed = []

    def inside(x, y):
        if not (0 <= x < cols and 0 <= y < rows):
            return False
        return not (cut and cut[0] <= x < cut[0] + cut[2] and cut[1] <= y < cut[1] + cut[3])

    def straddles(x, y, w, d):
        for x1, y1, x2, y2 in parts:
            if x1 == x2 and x < x1 < x + w and y < y2 and y + d > y1:
                return True
            if y1 == y2 and y < y1 < y + d and x < x2 and x + w > x1:
                return True
        return False

    for theme in themes:
        for item in THEMES[theme]:
            w, d, flat = DIM[item]
            for rot in rnd.sample([0, 1], 2):
                dw, dd = (d, w) if rot else (w, d)
                spots = [(x, y) for x in range(cols) for y in range(rows)]
                rnd.shuffle(spots)
                ok = None
                for x, y in spots:
                    if not all(inside(x + i, y + j) for i in range(dw) for j in range(dd)) or straddles(x, y, dw, dd):
                        continue
                    if not flat and any(not DIM[p["id"]][2] and p["x"] < x + dw and p["x"] + p["dw"] > x and p["y"] < y + dd and p["y"] + p["dd"] > y for p in placed):
                        continue
                    ok = (x, y, rot, dw, dd)
                    break
                if ok:
                    placed.append(dict(id=item, x=ok[0], y=ok[1], rot=ok[2], dw=ok[3], dd=ok[4]))
                    break
    return [dict(id=p["id"], x=p["x"], y=p["y"], rot=p["rot"]) for p in placed]


def state(slug, cfg):
    layout, bound, wall, (ftype, fidx), (roof, rcol), roofmode, facade, sea, themes = cfg
    walls = ["#f4efe6", "#cfd4d9", "#b7c9b0", "#bcd7ea", "#e8c9c4", "#e6d3a3", "#c9795b", "#2b3a55", "#2f5d4a", "#d9a93a", "#cdbfe3", "#3a3d42", "#c6e8d8", "#f2c6a0", "#2c7a7b", "#7a5a46"]
    return dict(layout=layout, bound=bound, items=furnish(layout, themes, sum(map(ord, slug))), wall=wall, wallHex=walls[wall], wallName="x", floorType=ftype, floor=fidx,
                roof=roof, roofCol=rcol, facade=facade, showRoof=roofmode != "none", seeThru=roofmode == "ghost", sea=sea)


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for slug, cfg in S.items():
            pg = b.new_page(viewport={"width": 1440, "height": 900})
            pg.add_init_script("try{localStorage.setItem('hd-theme','light');localStorage.setItem('hd-consent',JSON.stringify({v:1,analytics:false,ts:Date.now()}));localStorage.setItem('hd-builder-v1',%s)}catch(e){}" % json.dumps(json.dumps(state(slug, cfg))))
            pg.goto(BASE + "/builder", wait_until="networkidle")
            pg.wait_for_timeout(500)
            data = pg.evaluate("document.getElementById('bdCanvas').toDataURL('image/png')")
            pg.close()
            tmp = os.path.join(OUT, slug + ".png")
            open(tmp, "wb").write(base64.b64decode(data.split(",")[1]))
            im = Image.open(tmp).convert("RGB")
            w, h = im.size
            im.crop((0, 0, w, int(w / 1.6))).resize((960, 600), Image.LANCZOS).save(os.path.join(OUT, slug + ".webp"), "WEBP", quality=86, method=6)
            os.remove(tmp)
            print("wrote", slug + ".webp")
        b.close()
    plan = os.path.join(ROOT, "static", "img", "feature-2d.webp")      # the floor-plan collection uses the real plan drawing
    if os.path.exists(plan):
        shutil.copy(plan, os.path.join(OUT, "house-design-plan.webp"))
        print("wrote house-design-plan.webp")


if __name__ == "__main__":
    sys.exit(main())