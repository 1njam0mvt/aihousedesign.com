"""Studio routes built around the site's measured plan engine."""
import base64
import json
import math
import re
import os
import struct
from contextlib import closing
from dataclasses import replace
from io import BytesIO, StringIO
from pathlib import Path

from flask import Blueprint, abort, current_app, jsonify, render_template, request, send_file, url_for
from PIL import Image, ImageOps, UnidentifiedImageError

from core import ai, seo, site_sections
from core.design_directory import PHOTO_TASKS
from core.menu_previews import MENU_PREVIEWS
from core.studio_guides import GUIDES

studio = Blueprint("studio", __name__)
FLAGSHIPS = {
    "floor-plan-generator": ("Floor Plans", "AI Floor Plan Generator", "Generate a measured concept from plot size, rooms and floors.", "floorplan", "feature-2d.webp"),
    "ai-3d-model-generator": ("3D & Visualization", "3D Model Generator", "Generate a house massing model from a floor plan and export it as GLB.", "model", "builder-preview.webp"),
    "image-to-video": ("3D & Visualization", "Image to Video", "Animate your photos in a landscape or portrait clip and download it.", "video", "features/interior-design-after-480.webp"),
    "home-addition-visualizer": ("Exterior & Landscape", "Home Addition Visualizer", "Describe the addition and the existing architecture you want to preserve.", "photo", "house-white.webp"),
    "ai-furniture-generator": ("Furniture & Staging", "AI Furniture Generator", "Explore original furniture concepts or stage your own room photo.", "photo", "features/interior-design-after-480.webp"),
    "image-to-dxf": ("Image to CAD", "Image to DXF / DWG", "Trace horizontal and vertical lines from a clear drawing at a scale you set.", "cad", "collections/house-design-plan.webp"),
}
PRESETS = {
    "home-addition-visualizer": ("outdoor-design", "Home addition"),
    "ai-furniture-generator": ("interiors", "Furniture generator"),
}
PHOTO_GROUPS = {"interiors": "Interior Design", "outdoor-design": "Exterior & Landscape",
                "visualization": "3D & Visualization"}


def tools():
    entries = {"/" + key: (*item[:3], item[4]) for key, item in FLAGSHIPS.items()}
    for (group, name), path in site_sections.PHOTO_ROUTES.items():
        page = site_sections.PAGES[path]
        entries["/ai-studio/tool/" + path.rsplit("/", 1)[-1]] = (
            PHOTO_GROUPS[group], name, page.summary, MENU_PREVIEWS.get(name, page.image))
    for slug, title, info, _, visual, *_ in site_sections.FEATURE_ROWS:
        path = "/features/" + slug
        if path not in {site_sections.PHOTO_ENTRY_POINTS.get(key) for key in PRESETS.values()}:
            entries[path] = ("Design Workflows", title, info, visual[0])
    return entries


@studio.get("/ai-studio")
def hub():
    return render_template("studio_workspace.html", studio_tools=tools(), active=None,
                           ld=[seo.breadcrumb([("Home", "/"), ("AI Design Studio", "/ai-studio")])])


def _image_to_video_feature():
    """The /image-to-video studio URL renders the feature page itself
    (Dec 2026, crawl rebuild): the old studio shell — sidebar, Switch
    tool dropdown, 3-step guide, 2-question FAQ — is replaced by the
    two-column workbench + preview video + hero loop + mode rows + why +
    how + explore + 8 FAQs, the same content as
    /features/image-to-video, canonicalised to it. The context mirrors
    app.section_page for that path (photo_task/mode/prompt are None
    there: the page action is "#room-animation", not a /design-studio/
    preset, and the workbench has no photo_preset)."""
    path = site_sections.ROOM_ANIMATION
    workbench = site_sections.WORKBENCH[path]
    page = site_sections.PAGES[path]
    page = replace(page, title=re.sub(r"<[^>]+>", "", workbench.get("page_title") or workbench["hero_title"]),
                   summary=workbench.get("hero_lead", page.summary))
    parts = path.strip("/").split("/")
    crumbs = [("Home", "/")]
    for index in range(1, len(parts)):
        parent = "/" + "/".join(parts[:index])
        if parent in site_sections.HUBS:
            crumbs.append((site_sections.HUBS[parent][0], parent))
        elif parent in site_sections.PAGES:
            crumbs.append((site_sections.PAGES[parent].title, parent))
    crumbs.append((page.title, path))
    faqs = tuple(workbench["faq"])
    image_file = workbench["hero_image"].removeprefix("img/")
    image = url_for("static", filename="img/" + image_file)
    try:
        with Image.open(Path(current_app.static_folder) / "img" / image_file) as im:
            image_size = im.size
    except OSError:
        image_size = (1200, 800)
    return render_template("site_section.html", page=page, path=path, crumbs=crumbs, faqs=faqs,
                           ld=[seo.breadcrumb(crumbs), seo.faq_ld(faqs)],
                           canonical=seo.url(path), preview=(image, workbench.get("hero_alt", page.alt)),
                           image_size=image_size, comparison=None, photo_task=None, photo_mode=None,
                           photo_prompt=None, photo_review=None,
                           photo_service_configured=bool(os.getenv("POLLINATIONS_API_KEY")),
                           solution_plan=None, workbench=workbench, room_animation=True, kind="video",
                           room_reel=True, media_examples=[], finish_surface=None,
                           construction_reel=False, directory=site_sections.directory_items(path),
                           plans=(), language_guides=(),
                           robots="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1")


def workspace(key, custom=None):
    if key == "image-to-video" and not custom:
        return _image_to_video_feature()
    if custom:
        path = "/features/tools/" + key
        match = next((item for item, candidate in site_sections.PHOTO_ROUTES.items() if candidate == path), None)
        if not match:
            abort(404)
        page = site_sections.PAGES[path]
        category, title, summary, kind, image = PHOTO_GROUPS[match[0]], page.title, page.summary, "photo", page.image
    else:
        match = PRESETS.get(key)
        category, title, summary, kind, image = FLAGSHIPS[key]
    mode, prompt = PHOTO_TASKS[match[0]][match[1]] if match else (None, None)
    guide = GUIDES.get(key) if not custom else None
    structured = [seo.breadcrumb([("Home", "/"), ("AI Design Studio", "/ai-studio"), (title, request.path)])]
    if guide:
        structured.append(seo.faq_ld(guide["faq"]))
    return render_template("studio_workspace.html", studio_tools=tools(), active=key, guide=guide,
                           category=category, title=title, summary=summary, kind=kind, image=image,
                           photo_mode=mode, photo_prompt=prompt,
                           photo_service_configured=bool(os.getenv("POLLINATIONS_API_KEY")),
                           ld=structured)


@studio.get("/ai-studio/tool/<key>")
def custom_tool(key):
    return workspace(key, custom=True)


for _key in FLAGSHIPS:
    studio.add_url_rule("/" + _key, endpoint=_key, view_func=lambda key=_key: workspace(key), strict_slashes=True)


def plan_request(allow_sketch=False):
    if request.content_length is None or request.content_length > 48_000:
        abort(413)
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("prompt", ""), str) or len(data.get("prompt", "")) > 5000:
        abort(400)
    params, _ = ai.parse_request(data.get("prompt"))
    for key, bounds in {"w": (15, 150), "d": (20, 200), "beds": (1, 6), "floors": (1, 3)}.items():
        value = data.get(key)
        if value is not None:
            if type(value) is not int or not bounds[0] <= value <= bounds[1]:
                abort(400)
            params[key] = value
    footprint = data.get("footprint", "rectangle")
    if footprint not in ("rectangle", "l-shape"):
        abort(400)
    params["footprint"] = footprint
    segments = data.get("sketch_lines")
    if segments is not None and allow_sketch:
        if not isinstance(segments, list) or not 1 <= len(segments) <= 500:
            abort(400)
        rooms = []
        for line in segments:
            if (not isinstance(line, list) or len(line) != 4 or
                    not all(type(value) in (int, float) and 0 <= value <= 1000 for value in line)):
                abort(400)
            x, y, end_x, end_y = (value / .3048 for value in line)
            if (end_x == x) == (end_y == y):
                abort(400)
            rooms.append(dict(x=min(x, end_x), y=min(y, end_y), w=max(.4, abs(end_x-x)),
                              h=max(.4, abs(end_y-y)), type="wall"))
        width = max(room["x"] + room["w"] for room in rooms)
        depth = max(room["y"] + room["h"] for room in rooms)
        return params, dict(plot=dict(w=round(width, 2), d=round(depth, 2)), floors=1, floor_height=10,
                            built_area=round(sum(room["w"] * room["h"] for room in rooms)),
                            floor_list=[dict(level=0, rooms=rooms)], sketch=True)
    return ai.generate(params, seed=0)


@studio.post("/api/generate/floorplan")
def floorplan():
    _, plan = plan_request()
    return jsonify(plan=plan)


@studio.post("/api/studio/model-preview")
def model_preview():
    _, plan = plan_request(allow_sketch=True)
    return jsonify(plan=plan)


def massing_glb(plan, subdivisions=1, metallic=False):
    """Export a geometry-based concept from the same plan used by the viewer."""
    meshes = []
    height = plan["floor_height"] * .3048
    scale = .3048
    for level in plan["floor_list"]:
        y = level["level"] * height
        for room in level["rooms"]:
            x, z, w, d = [room[key] * scale for key in ("x", "y", "w", "h")]
            if w > 0 and d > 0:
                meshes.append((x, y, z, w, height - .10, d))
    vertices = []
    subdivisions = min(subdivisions, max(1, math.isqrt(120_000 // (12 * len(meshes)))))
    for x, y, z, w, h, d in meshes:
        corners = [(x,y,z), (x+w,y,z), (x+w,y,z+d), (x,y,z+d),
                   (x,y+h,z), (x+w,y+h,z), (x+w,y+h,z+d), (x,y+h,z+d)]
        for a,b,c,k in [(0,1,2,3),(7,6,5,4),(4,5,1,0),(3,2,6,7),(0,3,7,4),(1,5,6,2)]:
            origin, right, _, top = (corners[index] for index in (a,b,c,k))
            grid = [
                [tuple(o + (r-o)*column/subdivisions + (t-o)*row/subdivisions
                       for o, r, t in zip(origin, right, top))
                 for column in range(subdivisions + 1)]
                for row in range(subdivisions + 1)
            ]
            for row in range(subdivisions):
                for column in range(subdivisions):
                    first, second = grid[row][column:column+2]
                    fourth, third = grid[row+1][column:column+2]
                    vertices.extend((first, second, third, first, third, fourth))
    binary = b"".join(struct.pack("<3f", *vertex) for vertex in vertices)
    component_bounds = list(zip(*vertices))
    gltf = {
        "asset": {"version": "2.0", "generator": "AI House Design plan massing"},
        "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "material": 0}]}],
        "materials": [{"doubleSided": True, "pbrMetallicRoughness": {"baseColorFactor": [.62,.73,.70,1], "metallicFactor": .65 if metallic else 0, "roughnessFactor": .3 if metallic else .85}}],
        "buffers": [{"byteLength": len(binary)}],
        "bufferViews": [{"buffer": 0, "byteLength": len(binary), "target": 34962}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(vertices), "type": "VEC3",
                       "min": [min(axis) for axis in component_bounds], "max": [max(axis) for axis in component_bounds]}],
    }
    header = json.dumps(gltf, separators=(",", ":")).encode()
    header += b" " * (-len(header) % 4)
    return (struct.pack("<4sII", b"glTF", 2, 28 + len(header) + len(binary)) +
            struct.pack("<I4s", len(header), b"JSON") + header +
            struct.pack("<I4s", len(binary), b"BIN\0") + binary)


@studio.post("/api/generate/3d")
def model():
    _, plan = plan_request(allow_sketch=True)
    data = request.get_json()
    subdivisions = data.get("subdivisions", 1)
    if type(subdivisions) is not int or not 1 <= subdivisions <= 12:
        abort(400)
    return send_file(BytesIO(massing_glb(plan, subdivisions, data.get("pbr") is True)), mimetype="model/gltf-binary", as_attachment=True, download_name="house-concept.glb")


def trace(image, width, profile="general", skip_short=False):
    photo = ImageOps.exif_transpose(image).convert("L")
    photo.thumbnail((640, 640))
    w, h = photo.size
    cutoff = 82 if profile == "architectural" else 105
    marks = photo.point(lambda p: 255 if p < cutoff else 0)
    runs = []
    for horizontal in (True, False):
        previous = []
        rows, cols = (h, w) if horizontal else (w, h)
        min_length = max(10, cols // (12 if skip_short else 32 if profile == "architectural" else 24))
        for row in range(rows):
            first = None
            current = []
            for col in range(cols + 1):
                dark = col < cols and marks.getpixel((col, row) if horizontal else (row, col))
                if dark and first is None:
                    first = col
                if not dark and first is not None:
                    if col - first >= min_length:
                        current.append((first, col - 1))
                        if not any(abs(first - a) <= 4 and abs(col - 1 - b) <= 4 for a, b in previous):
                            runs.append((first,row,col-1,row) if horizontal else (row,first,row,col-1))
                    first = None
            previous = current
            if len(runs) > 2000:
                raise ValueError("Too much detail. Use a clean drawing with dark lines on a light background.")
    scale = width / w
    return [[round(a*scale, 4), round((h-b)*scale, 4), round(c*scale, 4), round((h-d)*scale, 4)]
            for a,b,c,d in runs], round(h*scale, 4)


@studio.post("/api/convert/dxf")
def convert():
    if request.content_length is None or request.content_length > 8 * 1024 * 1024:
        return jsonify(error="Choose an image smaller than 8 MB."), 413
    width = request.form.get("width", type=float)
    if width is None or not .1 <= width <= 1000 or "image" not in request.files:
        return jsonify(error="Choose an image and enter its real width in metres."), 400
    profile = request.form.get("profile", "general")
    if profile not in {"general", "architectural"}:
        return jsonify(error="Choose a supported trace profile."), 400
    upload = request.files["image"].stream
    preview = None
    try:
        is_pdf = re.match(rb"%PDF-[0-9]", upload.read(8))
        upload.seek(0)
        if is_pdf:
            import pypdfium2 as pdfium
            try:
                with pdfium.PdfDocument(upload.read()) as document:
                    with closing(document[0]) as page:
                        longest_edge = max(page.get_size())
                        if longest_edge <= 0:
                            raise ValueError("Invalid PDF page size")
                        with closing(page.render(scale=960 / longest_edge)) as bitmap:
                            page_image = bitmap.to_pil()
                            lines, height = trace(page_image, width, profile, request.form.get("skip_short") == "1")
                            png = BytesIO()
                            page_image.save(png, format="PNG")
                            preview = "data:image/png;base64," + base64.b64encode(png.getvalue()).decode("ascii")
            except (pdfium.PdfiumError, IndexError):
                return jsonify(error="Choose an accessible PDF with a readable first page."), 400
        else:
            with Image.open(upload) as image:
                if image.format not in {"JPEG", "PNG", "WEBP", "BMP"} or image.width * image.height > 16_000_000:
                    return jsonify(error="Choose a JPEG, PNG, WebP or BMP under 16 megapixels."), 400
                lines, height = trace(image, width, profile, request.form.get("skip_short") == "1")
    except (UnidentifiedImageError, ValueError, OSError, Image.DecompressionBombError):
        return jsonify(error="Use a clear, dark-line plan image. Dense photos may need manual tracing in Plan Studio."), 400
    if not lines:
        return jsonify(error="No straight lines were found. Try a clear, high-contrast drawing."), 422
    return jsonify(lines=lines, width=width, height=height, preview=preview)


@studio.post("/api/studio/dxf")
def export_dxf():
    import ezdxf

    if request.content_length is None or request.content_length > 512_000:
        abort(413)
    lines = request.get_json(silent=True)
    if not isinstance(lines, list) or not 1 <= len(lines) <= 2000:
        abort(400)
    drawing = ezdxf.new("R2010", units=6)
    drawing.layers.new("TRACE")
    model = drawing.modelspace()
    for line in lines:
        if (not isinstance(line, list) or len(line) != 4 or
                not all(type(value) in (int, float) and 0 <= value <= 200_000 for value in line)):
            abort(400)
        model.add_line(line[:2], line[2:], dxfattribs={"layer": "TRACE"})
    output = StringIO()
    drawing.write(output)
    return send_file(BytesIO(output.getvalue().encode()), mimetype="application/dxf",
                     as_attachment=True, download_name="traced-plan.dxf")
