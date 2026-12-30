"""AI Houses Design: Flask app (pages + JSON API)."""
import json
import os
import re
import smtplib
import threading
import tempfile
from pathlib import Path
import time
from email.message import EmailMessage
from dataclasses import replace
from functools import lru_cache
from urllib.parse import urlencode
from markupsafe import Markup, escape
from flask import Flask, send_from_directory, abort, jsonify, redirect, render_template, request, Response, url_for, g

from core import ai, catalog, seo, topics, real_photos, site_sections
from PIL import Image
from core.design_directory import (
    COMPARISONS, FEATURE_GROUPS, LANGUAGE_DESIGN_GUIDES, PHOTO_TASKS, RESOURCE_LINKS,
    SEARCH_GUIDES, SECTIONS, SOLUTIONS,
)
from core.challenges import community
from core.studio_images import pictures
from core.projects import projects
from core.studio_workspace import studio, FLAGSHIPS as STUDIO_FLAGSHIPS, tools as studio_tools
from core.menu_previews import MENU_PREVIEWS
from core.stages import BUILD_STAGES, BUILD_TOTAL_BUDGET, BUILD_TOTAL_DAYS
from core import pdfmini, insights
import base64, hashlib, hmac
from core.i18n import LANGS, get_dict
from core.planner import STYLES, FACINGS

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 30  # long browser cache for /static (faster pages)
EN = get_dict("en")["t"]

# ---------- language-prefixed URLs (Dec 2026) ----------
# English is the default and has NO prefix: "/" stays English exactly as it
# is now. Every other supported language lives under its own prefix:
# /hi/, /fr/, /es/ ... The prefix is stripped before Flask routes the
# request, and the language is carried in the WSGI environ so templates
# render in that language. /api, /static, /sitemap.xml, /robots.txt and the
# other root files never take a prefix. An unknown prefix (e.g. /xx/) is
# not a language, so it is left alone and 404s like any unknown page.
LANG_CODES = [c for c, _, _ in LANGS]
_LANG_SET = frozenset(LANG_CODES)
_DICT_CACHE = {}


def _dict_for(lang):
    d = _DICT_CACHE.get(lang)
    if d is None:
        d = get_dict(lang)["t"]
        _DICT_CACHE[lang] = d
    return d


def current_lang():
    """Language for this request: the URL prefix, else English."""
    try:
        return getattr(g, "lang", "en") or "en"
    except RuntimeError:
        return "en"


def current_dir():
    try:
        return getattr(g, "lang_dir", "ltr") or "ltr"
    except RuntimeError:
        return "ltr"


def lang_prefix(lang=None):
    """URL prefix for a language: '' for English, '/hi' for Hindi, ..."""
    lang = lang or current_lang()
    return "" if lang == "en" else "/" + lang


def lang_url(path, lang=None):
    """An internal path with the language prefix applied (English: unchanged)."""
    p = lang_prefix(lang)
    if not p:
        return path
    if path == "/":
        return p + "/"
    return p + path


def _t(key):
    """Template translation: current language, English fallback."""
    d = _dict_for(current_lang())
    return d.get(key, EN.get(key, key))


class _LangPrefixMiddleware:
    """Strip an optional /<lang>/ prefix before Flask routes the request."""

    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app

    def __call__(self, environ, start_response):
        path = environ.get("PATH_INFO", "/") or "/"
        lang = None
        if path != "/":
            first = path.lstrip("/").split("/", 1)[0]
            if first in _LANG_SET:
                lang = first
                rest = path[len(first) + 1:]
                environ["PATH_INFO"] = rest if rest.startswith("/") else "/" + rest
                environ["ahd.lang_path"] = path
        environ["ahd.lang"] = lang or "en"
        return self.wsgi_app(environ, start_response)


app.wsgi_app = _LangPrefixMiddleware(app.wsgi_app)


@app.before_request
def _set_lang():
    g.lang = request.environ.get("ahd.lang", "en")
    g.lang_dir = get_dict(g.lang)["dir"]
    orig = request.environ.get("ahd.lang_path")
    if g.lang == "en" and orig and (orig == "/en" or orig.startswith("/en/")):
        # Canonical English has no /en prefix: /en/... -> /...
        target = orig[3:] or "/"
        if not target.startswith("/"):
            target = "/" + target
        qs = request.query_string.decode("utf-8", "ignore")
        if qs:
            target += "?" + qs
        return redirect(target, code=301)



@lru_cache(maxsize=1024)
def _asset_fingerprint(path, mtime_ns, size):
    # Build systems can normalize timestamps. Only the bytes identify a release's asset.
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


@app.url_defaults
def _static_version(endpoint, values):
    if endpoint == "static" and values.get("filename"):
        try:
            path = Path(app.static_folder) / values["filename"]
            stat = path.stat()
            values["v"] = _asset_fingerprint(path, stat.st_mtime_ns, stat.st_size)
        except OSError:
            pass


def hero_photos():
    """Real photos for the home hero: put .webp/.jpg files in static/img/hero/ named like 1-foundation.webp, 2-framing.webp ...
    (sorted by name; the text after the number becomes the stage label). With 2+ photos the hero plays them as a cinematic sequence
    instead of the 3D model."""
    root = os.path.join(app.static_folder, "img", "hero")
    out = []
    try:
        names = sorted(f for f in os.listdir(root) if f.lower().endswith((".webp", ".jpg", ".jpeg", ".png")))
    except OSError:
        return out
    for f in names:
        label = re.sub(r"^\d+[-_ ]*", "", os.path.splitext(f)[0]).replace("-", " ").replace("_", " ").strip().title()
        out.append({"src": url_for("static", filename="img/hero/" + f), "label": label or "Home"})
    return out

# Shown on the legal pages. Set these env vars before going live.
SITE_NAME = os.getenv("SITE_NAME", "AI House Design")
CONTACT_EMAIL = os.getenv("CONTACT_EMAIL", "support@aihousesdesign.com")  # create this mailbox / forwarder
LEGAL_UPDATED = "9 October 2026"


# ---------- real images: kept OUT of the UI code, looked up by ID --------------------------------------------------------
# Photos live in their own folders (or on a CDN / S3 / Cloudinary bucket) and are found by name only:
#   gallery/<style>.<ext>            hero collage + "Styles" showcase
#   designs/<id>.<ext>               one specific design card (baseline thumbnail, always a plain static image)
#   designs/<style>-<N>bhk.<ext>     every card of that style + bedroom count
# Set ASSET_BASE_URL=https://cdn.example.com/aihouses to serve them from a bucket instead of /static/img.
# For a bucket, list the files in static/img/manifest.json: {"gallery": {"modern": "modern.webp"}, "designs": {"15": "15.webp"}}
# Anything without an image keeps its drawn illustration, and changing CSS/templates never touches these files.
ASSET_BASE_URL = os.getenv("ASSET_BASE_URL", "").rstrip("/")
_IMG_EXT = (".webp", ".jpg", ".jpeg", ".png")
_img_cache = {"t": 0, "data": {"gallery": {}, "designs": {}}}


def img_manifest():
    """{'gallery': {key: filename}, 'designs': {key: filename}} (re-scanned at most once a minute)."""
    if time.time() - _img_cache["t"] > 60:
        root = os.path.join(app.static_folder, "img")
        data = {}
        for folder in ("gallery", "designs"):
            found = {}
            try:
                for f in sorted(os.listdir(os.path.join(root, folder))):
                    if f.lower().endswith(_IMG_EXT):
                        found[os.path.splitext(f)[0]] = f
            except OSError:
                pass
            data[folder] = found
        try:  # optional file for images hosted elsewhere
            import json
            with open(os.path.join(root, "manifest.json"), encoding="utf-8") as fh:
                extra = json.load(fh)
            for folder in ("gallery", "designs"):
                data[folder].update({str(k): v for k, v in (extra.get(folder) or {}).items()})
        except (OSError, ValueError):
            pass
        _img_cache.update(t=time.time(), data=data)
    return _img_cache["data"]


def asset_url(folder, filename):
    if ASSET_BASE_URL:
        return f"{ASSET_BASE_URL}/{folder}/{filename}"
    return url_for("static", filename=f"img/{folder}/{filename}")


def art_img(style, hero=False):
    """<img> for a style picture if gallery/<style>.<ext> exists, else empty (the page draws the SVG instead)."""
    fn = img_manifest()["gallery"].get(style)
    if not fn:
        return ""
    alt = f"{_t('style.' + style)} house design: front elevation and 3D exterior view"
    load = 'loading="eager" fetchpriority="high"' if hero else 'loading="lazy"'
    return Markup(f'<img src="{escape(asset_url("gallery", fn))}" alt="{escape(alt)}" width="400" height="300" {load} decoding="async">')


def _lang_url_for(endpoint, **values):
    """url_for that keeps the visitor in the current language: internal page
    links gain the /<lang>/ prefix, while /static, /api and root files do
    not. English links are unchanged."""
    url = url_for(endpoint, **values)
    if (url.startswith("/static/") or url.startswith("/api/") or url in
            ("/sitemap.xml", "/robots.txt", "/favicon.ico", "/ads.txt", "/llms.txt",
             "/manifest.json", "/site.webmanifest", "/manifest.webmanifest",
             "/apple-touch-icon.png", "/apple-touch-icon-precomposed.png")):
        return url
    lang = current_lang()
    if lang == "en":
        return url
    if url == "/":
        return "/" + lang + "/"
    return "/" + lang + url


@app.context_processor
def inject():
    return dict(MENU_PREVIEWS=MENU_PREVIEWS, SECTION_NAV=site_sections, FEATURE_GROUPS=FEATURE_GROUPS, SOLUTIONS=SOLUTIONS,
                RESOURCE_LINKS=RESOURCE_LINKS, COMPARISONS=COMPARISONS, T=_t, LANGS=LANGS, TOPICS=topics.TOPICS, STYLE_KEYS=list(STYLES),
                CURRENT_LANG=current_lang(), LANG_DIR=current_dir(), url_for=_lang_url_for,
                total=len(catalog.DESIGNS), style_en=lambda k: _t("style." + k),
                SITE_NAME=SITE_NAME, CONTACT_EMAIL=CONTACT_EMAIL, LEGAL_UPDATED=LEGAL_UPDATED,
                YEAR=time.localtime().tm_year, IMG=img_manifest(), ASSET_BASE=ASSET_BASE_URL, art_img=art_img,
                SITE_URL=seo.SITE_URL, canonical=seo.SITE_URL + lang_url(request.path), site_ld=seo.site_ld(SITE_NAME),
                SEO_LINKS=[(v["nav"], v["path"]) for v in seo.ALL_PAGES.values() if v["kind"] == "landing"],
                BUILD_STAGES=BUILD_STAGES, BUILD_TOTAL_BUDGET=BUILD_TOTAL_BUDGET, BUILD_TOTAL_DAYS=BUILD_TOTAL_DAYS,
                FIRST_DESIGN_ID=catalog.DESIGNS[0]["id"], SITE_UPDATED=seo.UPDATED, photo_for=collection_photo, style_photo=STYLE_PHOTO)


def _int(name, default=None, lo=None, hi=None):
    try:
        v = int(request.args.get(name, ""))
    except ValueError:
        return default
    if lo is not None:
        v = max(lo, v)
    if hi is not None:
        v = min(hi, v)
    return v


# ---------- pages ----------
@app.route("/")
def index():
    featured = [catalog.card(d) for d in catalog.DESIGNS[:12]]
    for c in featured:  # real photo on the card where one is assigned (else the drawn plan stays)
        photo = real_photos.BY_DESIGN.get(c["id"])
        if photo:
            c["photo"] = {"src": url_for("static", filename="img/real-photos/" + photo["file"]), "alt": photo["alt"]}
    faqs_i18n = [(q, a, _t(q), _t(a)) for q, a in seo.HOME_FAQS]
    return render_template("index.html", featured=featured, stats=catalog.stats(), faqs=faqs_i18n, hero_photos=hero_photos(),
                           real_photos=real_photos.REAL_PHOTOS, room_cards=real_photos.ROOM_CARDS,
                           renders=real_photos.RENDERS, before_after=real_photos.BEFORE_AFTER,
                           use_cases=real_photos.USE_CASES, design_sections=SECTIONS,
                           ld=[seo.faq_ld(seo.HOME_FAQS)], explore=[v for v in seo.ALL_PAGES.values()])


@app.route("/gallery")
def gallery():
    return render_template("gallery.html", real_photos=real_photos.REAL_PHOTOS,
                           ld=[seo.breadcrumb([("Home", "/"), ("Gallery", "/gallery")])])


@app.route("/design-resources/", defaults={"slug": None})
@app.route("/design-resources/<slug>/")
def design_resources(slug):
    section = SECTIONS.get(slug)
    if slug and section is None:
        # 26 Dec 2026, round 2: a /design-resources/<slug> with an entry
        # in site_sections.ALIASES (from workbench_extras.ALIASES_ADD)
        # redirects instead of 404ing — e.g. /design-resources/guides/
        # -> /resources/guides. The catch-all never sees these URLs
        # because this route matches first.
        target = site_sections.ALIASES.get("/design-resources/" + slug)
        if target:
            return redirect(lang_url(target), code=301)
        abort(404)
    crumbs = [("Home", "/"), ("Design resources", url_for("design_resources"))]
    if section:
        crumbs.append((section.title, request.path))
    return render_template("design_resources.html", section=section, slug=slug, design_sections=SECTIONS,
                           photo_tasks=PHOTO_TASKS.get(slug, {}), search_guides=SEARCH_GUIDES.get(slug, ()),
                           language_guides=LANGUAGE_DESIGN_GUIDES if slug == "design-by-language" else (),
                           detail_path=site_sections.LEGACY_RESOURCES.get(slug),
                           detail_page=site_sections.PAGES.get(site_sections.LEGACY_RESOURCES.get(slug)),
                           interior_page=site_sections.PAGES["/features/interior-design"],
                           interior_references=[(name, alt, caption, resource_image_size("real-photos/" + name))
                                                for name, alt, caption in site_sections.INTERIOR_REFERENCES] if slug == "interiors" else (),
                           solution_examples=resource_solution_examples() if slug == "solutions" else {},
                           ld=[seo.breadcrumb(crumbs)])


@lru_cache(maxsize=1)
def resource_solution_examples():
    examples = {}
    for role, filters in site_sections.SOLUTION_CATALOG_FILTERS.items():
        design = next((d for d in catalog.DESIGNS if all(d[key] == value for key, value in filters.items())), None)
        if design:
            examples[role] = catalog.meta(design)
    return examples


@app.route("/gallery/3d-renders")
def renders_gallery():
    return render_template("renders.html", renders=real_photos.RENDERS,
                           ld=[seo.breadcrumb([("Home", "/"), ("Gallery", "/gallery"),
                                               ("3D renders", "/gallery/3d-renders")])])


@app.route("/design-studio/")
def design_studio():
    group_key = request.args.get("group")
    old_task = request.args.get("task")
    group = PHOTO_TASKS.get(group_key, {})
    # Dec 2026, round 2: "Room cleaner" was unified into the canonical
    # "Furniture removal" entry (declutter page) — the old task preset no
    # longer exists, so old ?task=Room+cleaner links 301 to the canonical
    # page instead of rendering the studio with no preset.
    if old_task == "Room cleaner" and "preset" not in request.args:
        return redirect(lang_url("/features/declutter-empty-room") + "#photo-studio", code=301)
    if old_task in group and "preset" not in request.args:
        key = group_key, old_task
        destination = site_sections.PHOTO_ENTRY_POINTS.get(key, site_sections.PHOTO_ROUTES[key])
        anchor = "#finish-preview" if destination in site_sections.FINISH_SURFACES and not os.getenv("POLLINATIONS_API_KEY") else "#photo-studio"
        return redirect(lang_url(destination) + anchor, code=301)
    task_name = request.args.get("preset", old_task)
    mode, prompt = group.get(task_name, ("generate", ""))
    return render_template("design_studio.html", photo_mode=mode, photo_prompt=prompt,
                           photo_task=task_name if task_name in group else None,
                           photo_review=site_sections.PHOTO_REVIEW[mode], ld=[seo.breadcrumb([("Home", "/"),
                           ("Design studio", request.path)])])


@app.post("/api/studio/dwg")
def studio_dwg():
    import ezdwg
    if request.content_length is None or request.content_length > 512_000:
        abort(413)
    lines = request.get_json()
    if not isinstance(lines, list) or not 1 <= len(lines) <= 4000:
        abort(400)
    drawing = ezdwg.new()
    model = drawing.modelspace()
    for line in lines:
        if (not isinstance(line, list) or len(line) != 4 or
                not all(type(v) in (int, float) and 0 <= v <= 1001 for v in line)):
            abort(400)
        model.add_line((line[0], line[1], 0), (line[2], line[3], 0))
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "house-plan.dwg"
        drawing.save(path)
        return Response(path.read_bytes(), mimetype="application/octet-stream",
                        headers={"Content-Disposition": "attachment; filename=house-plan-metres.dwg"})


@app.route("/design/<int:design_id>")
def design(design_id):
    d = catalog.BY_ID.get(design_id)
    if not d:
        abort(404)
    m = catalog.meta(d)
    topic_slug = {"village": "village-house-design", "assam": "assam-type-house-design", "duplex": "duplex-house-design",
                  "modern": "modern-house-design", "contemporary": "modern-house-design", "minimalist": "minimalist-house-design",
                  "passive": "passive-house-design", "compact": "small-house-design", "lowcost": "low-cost-village-house-design"}.get(m["style"])
    t = topics.BY_SLUG.get(topic_slug) if topic_slug else None
    crumbs = [("Home", "/"), ("Gallery", "/gallery")] + ([(t["title"], f"/topic/{t['slug']}")] if t else []) + [(m["name"], f"/design/{m['id']}")]
    return render_template("design.html", d=m, topic=t, ld=[seo.breadcrumb(crumbs)])


@app.route("/designer")
def designer():
    return render_template("designer.html", faqs=seo.DESIGNER_FAQS,
                           ld=[seo.breadcrumb([("Home", "/"), ("AI Designer", "/designer")]), seo.webapp_ld(SITE_NAME), seo.faq_ld(seo.DESIGNER_FAQS)])


@app.route("/topic/<slug>")
def topic(slug):
    t = topics.BY_SLUG.get(slug)
    if not t:
        abort(404)
    items = _topic_items(t)
    cards = [catalog.card(d) for d in items[:12]]
    crumbs = [("Home", "/"), ("Gallery", "/gallery"), (t["title"], f"/topic/{slug}")]
    return render_template("topic.html", t=t, count=len(items), cards=cards, preview=_design_preview(t),
                           ld=[seo.breadcrumb(crumbs), seo.itemlist_ld(cards)])


def _topic_items(t):
    f = t["filt"]
    return catalog.search(predicate=topics.predicate(t), max_cost=f.get("max_cost"), max_area=f.get("max_area"))


# ---------- SEO landing pages and guides (one search intent per URL) ----------
def _design_preview(topic):
    if topic:
        photo = collection_photo(topic["slug"])
        if photo:
            return photo, topic["title"] + " collection"
    return url_for("static", filename="img/feature-ai.webp"), "Modern house exterior design concept"


def _landing_view(key, use_canonical=False):
    def view():
        p = seo.ALL_PAGES[key]
        canonical = seo.url(lang_url(p["path"])) if use_canonical else None
        cards, count, t = [], 0, None
        if p.get("topic"):
            t = topics.BY_SLUG[p["topic"]]
            items = _topic_items(t)
            count, cards = len(items), [catalog.card(d) for d in items[:8]]
        crumbs = [("Home", "/")] + ([("Guides", "/guides/")] if p["kind"] == "guide" else []) + [(p["nav"], p["path"])]
        preview = _design_preview(t)
        ld = [seo.breadcrumb(crumbs)] + ([seo.faq_ld(p["faqs"])] if p.get("faqs") else []) + \
             ([seo.article_ld(p, SITE_NAME, preview[0])] if p["kind"] == "guide" else [])
        related = [(seo.ALL_PAGES[r]["nav"], seo.ALL_PAGES[r]["path"]) for r in p["related"]]
        canonical_context = {"canonical": canonical} if canonical else {}
        return render_template("landing.html", p=p, cards=cards, count=count, topic=t, preview=preview, crumbs=crumbs, ld=ld, related=related,
                               designer_url=p.get("cta_url") or url_for("designer") + "?" + urlencode(p["cta"]), **canonical_context)
    return view


for _key, _p in seo.ALL_PAGES.items():
    app.add_url_rule(_p["path"], endpoint="seo_" + re.sub(r"\W", "_", _key), view_func=_landing_view(_key))


@app.route("/guides/")
def guides():
    items = [v for v in seo.ALL_PAGES.values() if v["kind"] == "guide"]
    return render_template("guides.html", items=items,
                           ld=[seo.breadcrumb([("Home", "/"), ("Guides", "/guides/")])])


@lru_cache(maxsize=32)
def resource_image_size(filename):
    try:
        with Image.open(Path(app.static_folder) / "img" / filename) as image:
            return image.size
    except OSError:
        # A referenced image may not be uploaded yet (or may be missing);
        # never let that 500 the whole page. The <img> still renders and
        # the size attributes are corrected on the next deploy.
        return (1200, 800)


def example_plans():
    choices = {}
    for design in catalog.DESIGNS:
        if (design["w"], design["d"]) in {(30, 40), (40, 60)} and design["facing"] in {"E", "N"}:
            key = (design["w"], design["d"], design["beds"], design["facing"])
            choices.setdefault(key, design)
    return [catalog.meta(choices[key]) for key in sorted(choices) if key[2] in {2, 3, 4}]


@app.get("/<path:page_path>", strict_slashes=False)
def section_page(page_path):
    path = "/" + page_path.rstrip("/")
    if path in site_sections.ALIASES:
        return redirect(lang_url(site_sections.ALIASES[path]), code=301)
    if path in site_sections.GUIDE_PATHS:
        if request.path != path:
            return redirect(lang_url(path), code=301)
        return _landing_view(site_sections.GUIDE_PATHS[path], use_canonical=True)()
    page = site_sections.PAGES.get(path)
    hub = site_sections.HUBS.get(path)
    if page is None and hub is None:
        abort(404)
    if request.path != path:
        return redirect(lang_url(path), code=301)
    if hub:
        overview = (
            ("Start with the output", "Use the designer for dimensioned concept plans, the Plan Studio to trace a measured sketch, or the photo studio to explore a visual idea."),
            ("Keep the project reference", "Save the source measurements or photograph before comparing finishes, layout or furniture. The original lets you check whether a revision preserved important details."),
        )
        page = site_sections.Page(*hub, overview, related=tuple(p for p in site_sections.HUBS if p != path))
    # Dec 2026 rebuild: a workbench page renders its tool panel, slider and
    # marketing sections from core/workbench_*.py (see BUILD-PLAN.md).
    workbench = site_sections.WORKBENCH.get(path)
    if workbench and workbench.get("hero_title"):
        # Dec 2026 hero fix: hero_title may carry a <span class="cap-red">
        # for the one red keyword (rendered |safe in the hero H1). The page
        # title feeds <title>, breadcrumbs and JSON-LD, so it stays plain.
        page = replace(page, title=re.sub(r"<[^>]+>", "", workbench.get("page_title") or workbench["hero_title"]),
                       summary=workbench.get("hero_lead", page.summary))
    if not workbench:
        # Translate the section title/summary for the current language.
        # The English text itself is the dict key; _t() falls back to English
        # when a string has no translation yet.
        page = replace(page, title=_t(page.title), summary=_t(page.summary))
    parts = path.strip("/").split("/")
    crumbs = [(_t("Home"), "/")]
    for index in range(1, len(parts)):
        parent = "/" + "/".join(parts[:index])
        if parent in site_sections.HUBS:
            crumbs.append((_t(site_sections.HUBS[parent][0]), parent))
        elif parent in site_sections.PAGES:
            crumbs.append((_t(site_sections.PAGES[parent].title), parent))
    crumbs.append((page.title, path))
    faqs = tuple(workbench["faq"]) if workbench and workbench.get("faq") else site_sections.FAQ_ITEMS
    if path == "/resources/faq":
        faqs = (*faqs, *FAQS)
    preset = site_sections.photo_preset(page.action[1])
    photo_task, photo_mode, photo_prompt = preset if preset else (None, None, None)
    if workbench:
        # The workbench panel carries its own photo form; the legacy photo
        # workflow include is skipped (the template also guards on workbench).
        photo_task = None
        if workbench.get("photo_preset"):
            wb_group, wb_label = workbench["photo_preset"]
            wb_mode, wb_task_prompt = site_sections.PHOTO_TASKS.get(wb_group, {}).get(wb_label, (None, None))
            photo_mode = wb_mode
            template = workbench.get("prompt_template") or wb_task_prompt or ""
            # Dec 2026 fix: modal options became image tiles (dicts with
            # label/image/alt) in the 7-point rebuild, so the first option
            # is a dict, not a string. section_page crashed with
            # "replace() argument 2 must be str, not dict" on every page
            # whose modal has dict options (interior-design,
            # room-design-concept) — a 500 on the live preview. Take the
            # label when the option is a dict.
            room_option = ""
            if workbench.get("modal") and workbench["modal"].get("options"):
                room_option = workbench["modal"]["options"][0]
                if isinstance(room_option, dict):
                    room_option = room_option.get("label", "")
            # Dec 2026 interior rebuild: the room value now comes from the
            # "room-type" group modal (hidden input), not the old entry-level
            # modal. Only seed values["room"] from the old modal when it
            # exists and is non-empty (room-design-concept still uses it);
            # otherwise the alias below fills it from "room-type". Seeding
            # an empty "room" would block the alias and leave {room}
            # unresolved in the prompt.
            values = {}
            if room_option:
                values["room"] = room_option
            for group in workbench.get("groups", []):
                if group.get("default"):
                    values[group["id"]] = group["default"]
            for alias, source in (("style", "design-style"), ("mode", "design-mode"),
                                  ("room", "room-type"),
                                  ("type", "cabinet-type"), ("type", "space-type"),
                                  ("color", "cabinet-color"), ("transition", "transition-type"),
                                  ("duration", "duration"), ("aspect", "aspect"),
                                  ("motion", "drone-motion")):
                if alias not in values and source in values:
                    values[alias] = values[source]
            for key, value in values.items():
                # Guard: a group default could also be a dict tile one day,
                # or a multi-select list (exterior-paint "area" default is
                # ["Siding", "Trim", "Front Door"] — a list crashed
                # replace() with "argument 2 must be str, not list", a
                # 500 on the live preview). Join lists for the prompt.
                if isinstance(value, dict):
                    value = value.get("label", "")
                elif isinstance(value, list):
                    value = ", ".join(
                        v.get("label", "") if isinstance(v, dict) else str(v)
                        for v in value
                    )
                template = template.replace("{" + key + "}", value)
            photo_prompt = template
    if page.kind == "solution":
        roles = [role for role, destination in site_sections.SOLUTION_DESTINATIONS.items() if destination == path]
        solution_plan = next((resource_solution_examples()[role] for role in roles if role in resource_solution_examples()), None)
    else:
        solution_plan = None
    comparison = None if workbench else site_sections.COMPARISON_IMAGES.get(path)
    image_file = f"features/{comparison[0]}-after-1200.webp" if comparison else page.image
    image_alt = comparison[2] if comparison else page.alt
    image = url_for("static", filename="img/" + image_file)
    if workbench and workbench.get("hero_image"):
        image_file = workbench["hero_image"].removeprefix("img/")
        image_alt = workbench.get("hero_alt", image_alt)
        image = url_for("static", filename="img/" + image_file)
    ld = [seo.breadcrumb(crumbs), seo.faq_ld(faqs)]
    if path == "/features":
        ld.append(seo.webapp_ld(SITE_NAME))
    if page.kind == "article":
        ld.append({**seo.article_ld({"h1": page.title, "desc": page.summary, "path": path}, SITE_NAME, image),
                   "datePublished": "2026-12-12", "dateModified": "2026-12-12"})
    canonical = seo.url(lang_url("/designer" if path in {"/login", "/signup", "/app"} else path))
    return render_template("site_section.html", page=page, path=path, crumbs=crumbs, faqs=faqs, ld=ld,
                           canonical=canonical, preview=(image, image_alt), image_size=resource_image_size(image_file),
                           comparison=comparison, photo_task=photo_task, photo_mode=photo_mode,
                           photo_prompt=photo_prompt, photo_review=site_sections.PHOTO_REVIEW.get(photo_mode),
                           photo_service_configured=bool(os.getenv("POLLINATIONS_API_KEY")),
                           solution_plan=solution_plan, workbench=workbench,
                           # Dec 2026, G4: the room-video editor lives on the
                           # studio page (/image-to-video) only — never on a
                           # feature page. The feature page ends at FAQ + CTA
                           # like the competitor's; its Generate plays the
                           # selected animation in the hero preview instead.
                           room_animation=False,
                           kind="video" if path == site_sections.ROOM_ANIMATION else None,
                           # Dec 2026, G4/G5: the furnishing-transition reel
                           # is legacy studio content — it renders on the
                           # interior-design page and the video-planning
                           # guide only, not on image-to-video or
                           # virtual-staging (whose FAQ says the page has
                           # no video, which is true again once the reel
                           # is gone from it).
                           room_reel=path in {"/features/interior-design",
                                              "/resources/guides/video-planning"},
                           media_examples=[(filename, alt, resource_image_size(filename))
                                           for filename, alt in site_sections.MEDIA_EXAMPLES.get(path, ())],
                           finish_surface=site_sections.FINISH_SURFACES.get(path),
                           construction_reel=path in {"/resources/guides/video-planning",
                                                      "/resources/guides/visualization", "/resources/community-gallery"},
                           directory=site_sections.directory_items(path),
                           plans=example_plans() if path in {"/resources/floor-plan-examples", "/resources/templates",
                                                           "/features/ai-house-design", "/features/chat-edit-design"} else (),
                           language_guides=LANGUAGE_DESIGN_GUIDES if path == "/resources/guides/languages" else (),
                           robots="noindex,follow" if path in {"/login", "/signup", "/app"} else
                           "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1")


# ---------- info / legal pages ----------
FAQS = [
    (f"What is {SITE_NAME}?",
     "A free library of house design ideas with 2D plans, 3D models and a 4D construction timeline, plus an AI designer "
     "that generates a plan from a short description of your plot, family and budget."),
    ("Are the plans ready to build from?",
     "No. Every plan is an illustrative concept. Always have a licensed architect or structural engineer verify the "
     "structure, local bylaws, setbacks and costs before you build."),
    ("How accurate are the cost estimates?",
     "They are rough figures in Indian rupees (lakh), based on the built-up area and the style of the house. Real costs "
     "change with location, materials, labour and finishes, so treat them as a starting point only."),
    ("How does the AI designer work?",
     "Describe what you need, for example \"3 bedroom modern house 30x40 two floors\". The designer reads the numbers and "
     "style words, fills any missing details with feasible defaults and draws a plan that fits your plot. "
     "If the site owner has enabled it, it also adds short design tips written by an AI model."),
    ("Which languages are supported?",
     "English, Hindi, Spanish, French, Arabic, Bengali, Chinese, Japanese, German, Portuguese, Korean and Italian. "
     "Use the language menu at the top right of any page."),
    ("What do 2D, 3D and 4D mean here?",
     "2D is the floor plan, 3D is a model you can rotate and zoom, and 4D adds time: a day and night view and a "
     "step by step construction timeline from foundation to finishing."),
    ("Can I download a plan?",
     "Yes. Open a design and use the download button to save the plan as an SVG file. SVG opens in any browser and "
     "in most design tools."),
    ("Do I need an account?",
     "No. There is no sign up or login. Your theme and language choices are saved only in your own browser."),
    ("What happens to what I type in the AI designer?",
     "It is used to generate your plan and is not stored by us. See the Privacy page for details."),
    ("Do the designs show real photos?",
     "The gallery includes 35 owner-supplied floor plans, cutaways and renders for inspiration. Featured plans link to "
     "catalog designs with their own 2D concept plans, rotatable models and construction timelines."),
    ("Which plot sizes and house types are covered?",
     "Plots from 20x30 ft up to 80x100 ft, in single-floor, duplex and triple-floor homes with 1 to 6 bedrooms, in styles "
     "such as modern, village, Assam type, luxury villa, low cost, passive eco and compact. You can filter by "
     "style, bedrooms, floors and facing, and sort by cost or area."),
    ("I found a mistake or have a suggestion. What do I do?",
     "Please use the Contact page. Reports about wrong plans, translations or broken pages are very welcome."),
]


# ----------------------------------------------------------------------------------------------------------------
# Custom Dream House 3D Builder: page, PDF check-in and PDF export
# ----------------------------------------------------------------------------------------------------------------
def _load_ck_key():
    k = os.getenv("SECRET_KEY")
    if k:
        return k.encode()
    path = os.path.join(app.instance_path, ".builder_key")  # shared by all workers, survives restarts
    try:
        os.makedirs(app.instance_path, exist_ok=True)
        try:
            with open(path, "xb") as fh:
                key = os.urandom(32).hex().encode()
                fh.write(key)
                return key
        except FileExistsError:
            with open(path, "rb") as fh:
                return fh.read().strip()
    except OSError:
        return os.urandom(32).hex().encode()


_CK_KEY = _load_ck_key()
app.secret_key = _CK_KEY
app.config["DATABASE_URL"] = os.getenv("DATABASE_URL")
app.register_blueprint(community)
app.register_blueprint(pictures)
app.register_blueprint(projects)
app.register_blueprint(studio)
_CK_TTL = 12 * 3600
_ck_hits = {}


def _ck_token(name, email):
    payload = base64.urlsafe_b64encode(json.dumps({"n": name, "e": email, "t": int(time.time())}).encode()).decode().rstrip("=")
    sig = hmac.new(_CK_KEY, payload.encode(), hashlib.sha256).hexdigest()[:40]
    return payload + "." + sig


def _ck_verify(token):
    try:
        payload, sig = str(token).rsplit(".", 1)
        good = hmac.new(_CK_KEY, payload.encode(), hashlib.sha256).hexdigest()[:40]
        if not hmac.compare_digest(sig, good):
            return None
        data = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
        return data if time.time() - data["t"] < _CK_TTL else None
    except Exception:
        return None


def collection_photo(key):
    """Own photo for a collection or style: drop static/img/collections/<slug>.webp (or .jpg/.png) and it is used automatically."""
    base = os.path.join(app.static_folder, "img", "collections")
    for ext in ("webp", "jpg", "jpeg", "png", "avif"):
        if os.path.isfile(os.path.join(base, f"{key}.{ext}")):
            return url_for("static", filename=f"img/collections/{key}.{ext}")
    return None


# Style key -> collection slug used for the "Explore architectural styles"
# cards (see tools/import_photos.py STYLE_PHOTOS for the same mapping).
# Style-card photos live in static/img/collections/ under these slugs, so
# a card shows the site's own collection file (a real photo once one is
# dropped in; the site's own 3D render until then) instead of the Unsplash
# hotlink that was the fallback before. "compact" and "loft" have no
# dedicated collection: both use the small-house exterior, the closest
# match (the small-house collection already covers compact and loft).
STYLE_PHOTO = {
    "modern": "modern-house-design",
    "minimalist": "minimalist-house-design",
    "contemporary": "contemporary-house-design",
    "village": "village-house-design",
    "assam": "assam-type-house-design",
    "traditional": "traditional-house-design",
    "duplex": "duplex-house-design",
    "passive": "passive-house-design",
    "loft": "small-house-design",
    "farmhouse": "farmhouse-design",
    "bungalow": "bungalow-design",
    "villa": "villa-design",
    "lowcost": "low-cost-village-house-design",
    "compact": "small-house-design",
    "mansion": "mansion-design",
}


@app.route("/builder")
def builder():
    return render_template("builder.html", faqs=seo.BUILDER_FAQS, steps=seo.BUILDER_STEPS,
                           ld=[seo.breadcrumb([("Home", "/"), ("3D House Builder", "/builder")]), seo.builder_ld(SITE_NAME), seo.faq_ld(seo.BUILDER_FAQS),
                               seo.howto_ld("How to design a house in 3D", "Design a house step by step in the free 3D house builder and download it as an image or PDF.", seo.BUILDER_STEPS, "/builder")])


@app.route("/api/builder/checkin", methods=["POST"])
def builder_checkin():
    d = request.get_json(silent=True) or {}
    name = re.sub(r"\s+", " ", str(d.get("name", ""))).strip()[:80]
    email = str(d.get("email", "")).strip()[:120]
    phone = re.sub(r"[^0-9+()\-\s]", "", str(d.get("phone", "")))[:25]
    city = re.sub(r"\s+", " ", str(d.get("city", ""))).strip()[:60]
    ip = request.headers.get("X-Forwarded-For", request.remote_addr or "?").split(",")[0].strip()
    hits = [t for t in _ck_hits.get(ip, []) if time.time() - t < 600]
    if len(hits) >= 8:
        return jsonify(ok=False, error="Too many check-ins from this connection. Please try again in a few minutes."), 429
    if len(name) < 2:
        return jsonify(ok=False, error="Please enter your full name.", field="name"), 400
    if not re.fullmatch(r"[^@\s]{1,64}@[^@\s]{1,255}\.[A-Za-z]{2,}", email):
        return jsonify(ok=False, error="Please enter a valid email address.", field="email"), 400
    if not d.get("consent"):
        return jsonify(ok=False, error="Please tick the box to continue.", field="consent"), 400
    _ck_hits[ip] = hits + [time.time()]
    os.makedirs(app.instance_path, exist_ok=True)
    with open(os.path.join(app.instance_path, "builder_checkins.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M:%S"), "name": name, "email": email, "phone": phone, "city": city, "consent": True}, ensure_ascii=False) + "\n")
    return jsonify(ok=True, token=_ck_token(name, email), name=name)


def _data_url_jpeg(value, limit=3_000_000):
    m = re.fullmatch(r"data:image/jpeg;base64,([A-Za-z0-9+/=]+)", str(value or ""))
    if not m:
        return None
    raw = base64.b64decode(m.group(1))
    return raw if 0 < len(raw) <= limit and raw[:2] == b"\xff\xd8" else None


@app.route("/api/builder/pdf", methods=["POST"])
def builder_pdf():
    if (request.content_length or 0) > 9_000_000:
        return jsonify(ok=False, error="Design is too large."), 413
    d = request.get_json(silent=True) or {}
    who = _ck_verify(d.get("token"))
    if not who:
        return jsonify(ok=False, error="Please check in again to unlock the PDF.", code="checkin"), 401
    try:
        pdf = pdfmini.build_report(d.get("design") or {}, who, _data_url_jpeg(d.get("render")), _data_url_jpeg(d.get("inspiration")), SITE_NAME)
    except Exception as exc:  # never leak internals
        app.logger.exception("builder pdf failed: %s", exc)
        return jsonify(ok=False, error="Could not build the PDF. Please try again."), 500
    return Response(pdf, mimetype="application/pdf", headers={"Content-Disposition": 'attachment; filename="ai-house-design-blueprint.pdf"', "Cache-Control": "no-store"})


@app.route("/faq")
def faq():
    # One FAQPage for everything visible on the page (a page may only have one FAQPage block).
    all_faqs = FAQS + [(q, a) for q, a, _ in seo.FAQ_SEARCH]
    return render_template("faq.html", faqs=FAQS, search_faqs=seo.FAQ_SEARCH,
                           ld=[seo.breadcrumb([("Home", "/"), ("FAQ", "/faq")]), seo.faq_ld(all_faqs)])


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/cookies")
def cookies():
    return render_template("cookies.html")


_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_last_post = {}  # ip -> timestamp, a very small flood guard


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "GET":
        return render_template("contact.html", sent=request.args.get("sent") == "1", error=None, form={})
    f = {k: (request.form.get(k) or "").strip() for k in ("name", "email", "message")}
    if request.form.get("website"):  # honeypot field: real people leave it empty
        return redirect(url_for("contact", sent=1))
    error = None
    if not (1 <= len(f["name"]) <= 100):
        error = "Please enter your name."
    elif not _EMAIL_RE.match(f["email"]) or len(f["email"]) > 200:
        error = "Please enter a valid email address."
    elif not (10 <= len(f["message"]) <= 3000):
        error = "Please write a message between 10 and 3000 characters."
    ip = request.headers.get("X-Forwarded-For", request.remote_addr or "").split(",")[0].strip()
    if not error and time.time() - _last_post.get(ip, 0) < 30:
        error = "Please wait a few seconds before sending another message."
    if error:
        return render_template("contact.html", sent=False, error=error, form=f), 400
    _last_post[ip] = time.time()
    os.makedirs(app.instance_path, exist_ok=True)
    with open(os.path.join(app.instance_path, "contact_messages.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M:%S"), **f}, ensure_ascii=False) + "\n")
    _email_contact(f)
    return redirect(url_for("contact", sent=1))


def _email_contact(f):
    """Email the message to CONTACT_EMAIL when SMTP_HOST is set (SMTP_PORT, SMTP_USER, SMTP_PASS, SMTP_FROM optional).
    Runs in the background so the visitor never waits; the message is already saved to instance/contact_messages.jsonl."""
    host = os.getenv("SMTP_HOST")
    if not host:
        return

    def send():
        try:
            msg = EmailMessage()
            msg["Subject"] = f"[{SITE_NAME}] Message from " + re.sub(r"[\r\n]+", " ", f["name"])[:80]
            msg["From"] = os.getenv("SMTP_FROM", CONTACT_EMAIL)
            msg["To"] = CONTACT_EMAIL
            msg["Reply-To"] = f["email"]
            msg.set_content(f"Name: {f['name']}\nEmail: {f['email']}\n\n{f['message']}\n")
            port = int(os.getenv("SMTP_PORT", "587"))
            with (smtplib.SMTP_SSL if port == 465 else smtplib.SMTP)(host, port, timeout=10) as smtp:
                if port != 465:
                    smtp.starttls()
                if os.getenv("SMTP_USER"):
                    smtp.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS", ""))
                smtp.send_message(msg)
        except Exception as exc:  # never break the form because mail failed
            app.logger.warning("contact email failed: %s", exc)

    threading.Thread(target=send, daemon=True).start()


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


# ---------- API ----------
@app.route("/api/i18n/<lang>")
def api_i18n(lang):
    resp = jsonify(get_dict(lang))
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/api/stats")
def api_stats():
    return jsonify(catalog.stats())


@app.route("/api/designs")
def api_designs():
    style = request.args.get("style") or None
    if style and style not in STYLES:
        style = None
    facing = request.args.get("facing") or None
    if facing not in FACINGS:
        facing = None
    slug = request.args.get("topic")
    pred, max_cost, max_area = None, _int("max_cost"), _int("max_area")
    if slug in topics.BY_SLUG:
        t = topics.BY_SLUG[slug]
        pred = topics.predicate(t)
        max_cost = max_cost or t["filt"].get("max_cost")
        max_area = max_area or t["filt"].get("max_area")
    items = catalog.search(
        q=(request.args.get("q") or "")[:80], style=style, beds=_int("beds", None, 1, 6),
        floors=_int("floors", None, 1, 3), facing=facing, min_area=_int("min_area"),
        max_area=max_area, max_cost=max_cost, sort=request.args.get("sort", "popular"), predicate=pred)
    per = _int("per", 24, 1, 60)
    page = _int("page", 1, 1)
    chunk = items[(page - 1) * per: page * per]
    return jsonify({"total": len(items), "page": page, "per": per,
                    "has_more": page * per < len(items), "items": [catalog.card(d) for d in chunk]})


@app.route("/api/design/<int:design_id>")
def api_design(design_id):
    d = catalog.BY_ID.get(design_id)
    if not d:
        return jsonify({"error": "not found"}), 404
    plan = catalog.plan_for(design_id)
    return jsonify({"meta": catalog.meta(d), "plan": plan, "notes": ai.local_notes(d, plan)})


@app.route("/api/similar/<int:design_id>")
def api_similar(design_id):
    d = catalog.BY_ID.get(design_id)
    if not d:
        return jsonify({"items": []})
    items = catalog.search(style=d["style"], beds=d["beds"])
    items = [x for x in items if x["id"] != design_id][:6]
    return jsonify({"items": [catalog.card(x) for x in items]})


def _generated_payload(p, plan, lang, with_llm=True):
    notes = (ai.llm_notes(p, plan, lang) if with_llm else None) or ai.local_notes(p, plan)
    name = f"{p['style'].title()} {p['beds']} BHK House {p['w']}x{p['d']} ft"
    return {"meta": {"id": None, "style": p["style"], "beds": p["beds"], "floors": p["floors"], "w": p["w"],
                     "d": p["d"], "facing": p["facing"], "variant": p["variant"] + 1, "name": name,
                     "built_area": plan["built_area"], "cost": plan["cost"]},
            "plan": plan, "notes": notes, "reply": ai.reply_text(p, plan, lang)}


@app.route("/api/generate", methods=["POST"])
def api_generate():
    data = request.get_json(silent=True) or {}
    lang = data.get("lang", "en")
    params = {k: data.get(k) for k in ("style", "beds", "floors", "w", "d", "facing", "variant") if data.get(k) not in (None, "")}
    try:
        p, plan = ai.generate(params, seed=data.get("seed"))
    except (ValueError, TypeError):
        return jsonify({"error": "bad parameters"}), 400
    return jsonify(_generated_payload(p, plan, lang))


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    text = (data.get("message") or "")[:300]
    params, _ = ai.parse_request(text)
    p, plan = ai.generate(params, seed=data.get("seed"))
    return jsonify(_generated_payload(p, plan, data.get("lang", "en")))


# ---------- SEO ----------
@app.route("/ads.txt")
def ads_txt():
    return app.send_static_file("ads.txt")


@app.route("/robots.txt")
def robots():
    # /api/ stays crawlable on purpose: gallery cards load from it and Google needs it to render the page.
    # AI search and answer engines are allowed on purpose (set AI_CRAWLERS=block to opt out of AI training crawlers only).
    block = "\n".join(["Disallow: /api/builder/"])
    out = [f"User-agent: *\nAllow: /\n{block}\n"]
    retrieval = ["OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Applebot", "DuckAssistBot"]
    training = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot", "Amazonbot", "meta-externalagent"]
    for bot in retrieval:
        out.append(f"User-agent: {bot}\nAllow: /\n{block}\n")
    rule = "Disallow: /" if os.getenv("AI_CRAWLERS", "allow").lower() == "block" else f"Allow: /\n{block}"
    for bot in training:
        out.append(f"User-agent: {bot}\n{rule}\n")
    out.append(f"Sitemap: {seo.SITE_URL}/sitemap.xml\n")
    return Response("\n".join(out), mimetype="text/plain", headers={"Cache-Control": "public, max-age=3600"})


@app.route("/favicon.ico")
def favicon():
    # real multi-size .ico (16/32/48) at the root: Google and older browsers request exactly this URL
    return send_from_directory(os.path.join(app.static_folder, "img"), "favicon.ico", mimetype="image/x-icon")


@app.route("/apple-touch-icon.png")
@app.route("/apple-touch-icon-precomposed.png")
def apple_touch_icon():
    # iOS Safari asks for this at the root even when a <link> exists
    return send_from_directory(os.path.join(app.static_folder, "img"), "apple-touch-icon.png", mimetype="image/png")


@app.route("/manifest.json")
@app.route("/manifest.webmanifest")
@app.route("/site.webmanifest")  # registered first, so url_for('webmanifest') gives this one
def webmanifest():
    """Web app manifest, built in code (no file to misplace). Icons live in static/img/."""
    icon = lambda name, size, purpose: {"src": url_for("static", filename=f"img/{name}"), "sizes": f"{size}x{size}",
                                        "type": "image/png", "purpose": purpose}
    data = {
        "name": SITE_NAME, "short_name": "AI House",
        "description": "Free AI house design: 2D floor plans, 3D models and cost estimates in seconds.",
        "id": "/", "start_url": "/", "scope": "/", "display": "standalone", "orientation": "portrait-primary",
        "background_color": "#14262a", "theme_color": "#235d42",
        "categories": ["design", "productivity", "lifestyle"],
        "icons": [icon("icon-192.png", 192, "any"), icon("icon-256.png", 256, "any"),
                  icon("icon-512.png", 512, "any"), icon("icon-maskable-512.png", 512, "maskable")],
    }
    resp = Response(json.dumps(data, indent=2), mimetype="application/manifest+json")
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


def _lastmod():
    """Date of the newest change to templates / content code, so <lastmod> is real and moves only when the site changes."""
    root = os.path.dirname(os.path.abspath(__file__))
    newest = 0
    for folder in ("templates", "core"):
        for dirpath, _, files in os.walk(os.path.join(root, folder)):
            for fn in files:
                if fn.endswith((".html", ".py")):
                    newest = max(newest, os.path.getmtime(os.path.join(dirpath, fn)))
    return time.strftime("%Y-%m-%d", time.gmtime(newest or time.time()))


# path -> (priority, changefreq).  Google ignores priority and changefreq but other crawlers read them; lastmod is the one that counts.
_SM = {
    "/gallery/3d-renders": (0.8, "weekly"),
    "/": (1.0, "daily"), "/designer": (0.9, "weekly"), "/builder": (0.8, "weekly"), "/gallery": (0.8, "weekly"), "/faq": (0.8, "weekly"), "/contact": (0.5, "monthly"),
    "/free-ai-house-design/": (0.9, "weekly"), "/floor-plan-creator/": (0.9, "weekly"),
    "/modern-houses-design/": (0.8, "weekly"), "/elevation-design/": (0.8, "weekly"), "/small-houses-design/": (0.8, "weekly"),
    "/passive-houses-design/": (0.8, "weekly"), "/indian-village-house-design/": (0.8, "weekly"),
    "/guides/": (0.7, "weekly"),
    "/3d-house-design-ai/": (0.9, "weekly"), "/ai-home-exterior-design/": (0.8, "weekly"), "/ai-house-maker/": (0.9, "weekly"),
    "/house-design-statistics": (0.8, "monthly"), "/methodology": (0.6, "monthly"),
}


@app.route("/sitemap.xml")
def sitemap():
    guide_pages = [v["path"] for v in seo.ALL_PAGES.values() if v["kind"] == "guide"]
    landing_pages = [v["path"] for v in seo.ALL_PAGES.values() if v["kind"] == "landing"]
    core_pages = ["/", "/gallery", "/gallery/3d-renders", "/designer", "/builder", "/house-design-statistics", "/methodology", "/faq", "/contact"]
    rows = [(p, *_SM[p]) for p in core_pages + landing_pages + ["/guides/"]]
    rows += [(f"/topic/{t['slug']}", 0.7, "weekly") for t in topics.TOPICS]
    rows += [(p, 0.7, "monthly") for p in guide_pages]
    rows += [(url_for("design_resources", slug=slug), 0.7, "monthly") for slug in (None, *SECTIONS)]
    rows += [(path, 0.7, "monthly") for path in site_sections.PUBLIC_PATHS if path not in site_sections.GUIDE_PATHS]
    rows += [(path, .8, "monthly") for path in ("/ai-studio", *("/" + key for key in STUDIO_FLAGSHIPS))]
    rows += [(path, .65, "monthly") for path in studio_tools() if path.startswith("/ai-studio/tool/")]
    rows.append((url_for("design_studio"), 0.8, "monthly"))
    rows.append((url_for("community.challenges"), 0.7, "weekly"))
    rows += [(f"/design/{d['id']}", 0.4, "monthly") for d in catalog.DESIGNS[::4]]  # even sample across every style
    lm = _lastmod()
    body = "".join(f"<url><loc>{seo.SITE_URL}{p}</loc><lastmod>{lm}</lastmod><changefreq>{cf}</changefreq><priority>{pr:.1f}</priority></url>"
                   for p, pr, cf in rows)
    return Response('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                    + body + '</urlset>', mimetype="application/xml")


# ---------------------------------------------------------------- AI search: llms.txt, original data and method pages
def _page_lines(kind):
    return [f"- [{v['nav']}]({seo.url(v['path'])}): {v['desc']}" for v in seo.ALL_PAGES.values() if v["kind"] == kind]


def directory_lines():
    return [f"- [{section.title}]({seo.url(url_for('design_resources', slug=slug))}): {section.intro}"
            for slug, section in SECTIONS.items()] + [
                f"- [{title}]({seo.url(path)}): {summary}" for path, (title, summary) in site_sections.HUBS.items()
            ]


@app.route("/llms.txt")
def llms_txt():
    d = insights.compute()
    lines = [f"# {SITE_NAME}", "",
             f"> Free AI house design generator: 2D floor plans with dimensions, rotatable 3D models, front elevations, 4D construction timelines, rough cost estimates "
             f"and a 3D house builder. {d['total']:,} ready designs in {d['n_styles']} styles. No login needed to design.", "",
             "Plans are concepts, not approval or structural drawings. Costs are rough planning estimates. A licensed architect and engineer must verify any plan before construction.", "",
             "## Tools",
             f"- [Design studio]({seo.url('/design-studio/')}): trace a plan over an image, compare finish colours, arrange furniture and export a drawing",
             f"- [AI house designer]({seo.url('/designer')}): generate a 2D plan, 3D model and rough cost from plot size, bedrooms, floors and style",
             f"- [3D house builder]({seo.url('/builder')}): build a house in 3D with floors, boundary, furniture, finishes, roof and sea-view balcony; export PNG, JPG or PDF",
             f"- [House design gallery]({seo.url('/gallery')}): browse and filter all {d['total']:,} designs", "",
             "## Design resources"] + directory_lines() + ["", "## Topics"] + _page_lines("landing") + ["", "## Guides"] + _page_lines("guide") + ["",
             "## Data, method and trust",
             f"- [House design statistics]({seo.url('/house-design-statistics')}): sizes and estimated costs computed from all {d['total']:,} designs",
             f"- [Methodology]({seo.url('/methodology')}): how plans are generated and how costs are estimated, with limits",
             f"- [FAQ]({seo.url('/faq')}): common questions about the tools", f"- [Privacy policy]({seo.url('/privacy')})", f"- [Contact and corrections]({seo.url('/contact')})", "",
             "## Optional", f"- [Full text for AI systems]({seo.url('/llms-full.txt')}): facts, FAQs and statistics in one file"]
    return Response("\n".join(lines) + "\n", mimetype="text/plain", headers={"Cache-Control": "public, max-age=3600"})


@app.route("/llms-full.txt")
def llms_full():
    d = insights.compute()
    o = d["overall"]
    out = [f"# {SITE_NAME}: full reference", "", f"Updated {seo.UPDATED}. Site: {seo.SITE_URL}", "", "## What it is",
           f"{SITE_NAME} is a free web tool that generates house designs. Each design has a dimensioned 2D floor plan, a rotatable 3D model, front elevation views, "
           f"a 4D construction timeline and a rough build cost estimate. The library holds {d['total']:,} designs in {d['n_styles']} styles on {d['n_plots']} plot sizes. "
           "A separate 3D house builder lets users choose a base floor, boundary, furniture, finishes and roof and download an image or a PDF report.", "",
           "## How it works",
           "Plans come from a procedural planner that packs rooms into valid layouts from plot size, bedrooms, floors, style and facing direction. "
           "An optional language assistant can add short design notes. Cost is built area multiplied by a per-square-foot rate for the style. See the methodology page.", "",
           "## Limits",
           "Plans are concepts. They are not structural drawings, not approval drawings and do not apply local building rules. Estimates exclude land, permits, taxes, fees and furnishing. "
           "The tools do not convert photos into 3D models.", "",
           "## Key statistics (computed from the library)",
           f"- Designs: {d['total']:,}; styles: {d['n_styles']}; plot sizes: {d['n_plots']}",
           f"- Median built area: {o['median_area']:,.0f} sq ft; median estimated cost: Rs {o['median_cost']:.1f} lakh",
           f"- Lowest cost per sq ft by style: {d['cheapest']['label']} (Rs {d['cheapest']['psf']:,.0f}); highest: {d['priciest']['label']} (Rs {d['priciest']['psf']:,.0f})",
           f"- Source: {seo.url('/house-design-statistics')}", "", "## Frequently asked questions"]
    for q, a in list(seo.HOME_FAQS) + list(seo.DESIGNER_FAQS) + list(seo.BUILDER_FAQS):
        out += [f"### {q}", a, ""]
    out += ["## Design resources"] + directory_lines() + ["", "## Pages"] + _page_lines("landing") + _page_lines("guide") + ["", "## How to cite",
            f"{SITE_NAME}, {seo.url('/')}. For data, cite {seo.url('/house-design-statistics')} and the date shown on the page."]
    return Response("\n".join(out) + "\n", mimetype="text/plain", headers={"Cache-Control": "public, max-age=3600"})


@app.route("/house-design-statistics")
def house_stats():
    d = insights.compute()
    desc = (f"Original data from {d['total']:,} house plans: median built area {d['overall']['median_area']:,.0f} sq ft, median estimated cost Rs {d['overall']['median_cost']:.1f} lakh, by style, bedrooms and plot.")
    vars_ = ["Built area (sq ft)", "Estimated build cost (INR lakh)", "Cost per sq ft (INR)", "Style", "Bedrooms", "Floors", "Plot size", "Facing direction"]
    return render_template("statistics.html", d=d, desc=desc, updated=seo.UPDATED,
                           ld=[seo.breadcrumb([("Home", "/"), ("House design statistics", "/house-design-statistics")]),
                               seo.dataset_ld("House design statistics: sizes and estimated costs", desc, "/house-design-statistics", d["total"], vars_)])


@app.route("/methodology")
def methodology():
    rates = sorted(((catalog._label(k), v["rate"]) for k, v in STYLES.items()), key=lambda x: x[1])
    return render_template("methodology.html", rates=rates, d=insights.compute(), updated=seo.UPDATED,
                           ld=[seo.breadcrumb([("Home", "/"), ("Methodology", "/methodology")])])


@app.route("/healthz")
def healthz():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=os.getenv("FLASK_DEBUG") == "1")
    
