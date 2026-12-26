"""Workbench data — Section 3: 3D & Visualizations.

Pure data only: dicts, tuples and strings. No imports of site modules,
no side effects. Parent merges this into core/site_sections.py.

Notes (verified 2026-12-24):
- /features/image-to-video is NOT in this file: the parent builds that
  page's workbench data itself, because its panel must drive the site's
  existing _room_animation editor rather than the demo template's canvas.
- The site can make one tour per room and play them in order. It cannot
  yet chain rooms into a single video file, so no copy here claims that.
- /features/floor-plan-to-3d has no two-image same-scene pair: the
  split-view image (2D plan above, 3D interior below) is one file, so it
  is the hero and the slider is None.
- /features/room-planner has no true before/after pair in the zip, so its
  slider is None and the builder preview is the hero.
- /features/virtual-staging has no slider (slider is None) and does NOT
  reference the broken furnishing transition video
  (interior-furnishing-example.webm, 0:00/buffering). Its FAQ used to claim
  both; corrected Dec 2026 (preview-fit fix).
- static/video/courtyard-construction.mp4 exists on disk and is the
  six-stage Courtyard House construction film.
- The 3D model studio (/ai-3d-model-generator) builds a house massing
  model from a floor plan and exports GLB; it uses the house plan engine
  and straight-line tracing for overhead drawings, and perspective photos
  need a separate reconstruction workflow (see core/studio_guides.py).
  No credits anywhere: the site is free.
"""

# Dec 2026, 3D & Visualization: the six tools share one nav group
# (core/design_directory.py). Every one of the six pages lists the six
# in its panel tool switcher, so each tool is findable by name.
# Tool-switcher items are {label, url, hot, current} (SPEC-2026-12-26,
# Data <-> template contract). HOT only on Image to Video and Real
# Estate 3D Walkthrough. Mirrors TOOL_SWITCHER_3D in
# core/workbench_tour.py (this file stays import-free, per its header).
TOOL_SWITCHER_3D = [
    {"label": "Image to Video", "url": "/features/image-to-video", "hot": True, "current": False},
    {"label": "AI 3D Model Generator", "url": "/features/3d-model-generator", "hot": False, "current": False},
    {"label": "3D Showroom", "url": "/features/3d-showroom", "hot": False, "current": False},
    {"label": "Room Perspective Changer", "url": "/features/room-perspective-changer", "hot": False, "current": False},
    {"label": "Virtual Staging AI", "url": "/features/virtual-staging", "hot": False, "current": False},
    {"label": "Real Estate 3D Walkthrough", "url": "/features/3d-video-walkthrough", "hot": True, "current": False},
]


def _with_current(items, current_url):
    """Tool-switcher list with `current` set on the page using it."""
    return [
        {"label": item["label"], "url": item["url"], "hot": item["hot"],
         "current": item["url"] == current_url}
        for item in items
    ]
WORKBENCH = {
    "/features/3d-model-generator": {
        # Hero (Dec 2026, 18:40 IST screenshot 5 — the crawl's H1 was
        # wrong): "Design Your 3D Models with AI 3D Generator Free",
        # ONE red word ("Generator") per his final-design rule, buttons
        # "Start 3D Generation Now" / "Watch 3D Model", checkmarks
        # Free Trial / AI Powered / Professional Quality.
        "hero_title": "Design Your 3D Models with AI 3D <span class=\"cap-red\">Generator</span> Free",
        "page_title": "3D Model Generator",
        "hero_lead": (
            "Describe a model in words, upload a photo, or sketch it by "
            "hand — and get a detailed 3D model with realistic materials, "
            "ready to view and download. Free, no login, no signup."
        ),
        "hero_primary_button": "Start 3D Generation Now <span class=\"arr-r\" aria-hidden=\"true\">→</span>",
        "hero_primary_red": True,
        "hero_second_button": ("Watch 3D Model", "#tool-panel"),
        "badges": ["Free Trial", "AI Powered", "Professional Quality"],
        "preview_headline": "Generate 3D Models from Your Ideas",
        "preview_lead": (
            "Turn text, images, or sketches into detailed 3D models with "
            "realistic textures."
        ),
        "result_pill": "AI-Generated Result",
        "hero_image": "img/3d/poster-model-3d-turntable.webp",
        "hero_alt": "3D model turntable preview",
        # Hero beside the "Design Your 3D Models..." H1 is the turntable
        # VIDEO (the seamless loop), not the poster image — the competitor
        # shows the full video there. Same pattern as showroom /
        # walkthrough / tour (hero_section_video).
        "hero_section_video": "video/3d/model-3d-turntable-loop.mp4",
        "hero_section_video_poster": "img/3d/poster-model-3d-turntable.webp",
        "hero_section_video_alt": "3D model turntable preview",
        "hero_video": "video/3d/model-3d-turntable-loop.mp4",
        "hero_video_poster": "img/3d/poster-model-3d-turntable.webp",
        "hero_video_alt": "3D model turntable preview",
        # No badges — the crawl lists none (SPEC-2026-12-26 section 2).
        # No preview_actions (Dec 2026, 20:16 IST): the turntable video
        # already carries the download / copy / fullscreen buttons baked
        # into its frames — our overlay rendered a second set on top of
        # them. The video's own buttons stay, exactly like the competitor.
        "red_selected": True,  # Dec 2026, visual check G-A: selected states red, not green.
        "tool_switcher": _with_current(TOOL_SWITCHER_3D, "/features/3d-model-generator"),
        "tabs": [
            ("text", "Text"),
            ("image", "Image"),
            ("sketch", "Sketch"),
        ],
        # NOTE (26 Dec 2026, crawl): no upload strip on this page — the
        # Text tab is Title* + Prompt* only; the Image and Sketch tabs
        # carry their own upload groups.
        "groups": [
            # Text tab (Dec 2026, crawl): Title* + Prompt*.
            {
                "id": "title-text",
                "kind": "text",
                "label": "Title",
                "required": True,
                "placeholder": "e.g., Modern living room",
                "tab": "text",
            },
            {
                "id": "prompt",
                "kind": "notes",
                "label": "Prompt",
                "required": True,
                "placeholder": "Describe the 3D model you want to create...",
                "tab": "text",
            },
            # Image tab (Dec 2026, crawl): Title* + image + Optional Views
            # (Left / Right) + "Show More Views (5 more)" revealing five
            # more upload zones.
            {
                "id": "title-image",
                "kind": "text",
                "label": "Title",
                "required": True,
                "placeholder": "e.g., Modern living room",
                "tab": "image",
            },
            {
                "id": "image",
                "kind": "upload",
                "label": "Image",
                "tab": "image",
            },
            # "Optional Views" group heading (SPEC-2026-12-26 section 2).
            {
                "kind": "heading",
                "label": "Optional Views",
                "options": [],
                "tab": "image",
            },
            {
                "id": "left-view",
                "kind": "upload",
                "label": "Left View",
                "tab": "image",
            },
            {
                "id": "right-view",
                "kind": "upload",
                "label": "Right View",
                "tab": "image",
            },
            {
                "kind": "reveal",
                "label": "Show More Views (5 more)",
                "target": "more-views",
                "tab": "image",
            },
            {
                "id": "additional-view-1",
                "kind": "upload",
                "label": "Additional View 1",
                "tab": "image",
                "reveal": "more-views",
            },
            {
                "id": "additional-view-2",
                "kind": "upload",
                "label": "Additional View 2",
                "tab": "image",
                "reveal": "more-views",
            },
            {
                "id": "additional-view-3",
                "kind": "upload",
                "label": "Additional View 3",
                "tab": "image",
                "reveal": "more-views",
            },
            {
                "id": "additional-view-4",
                "kind": "upload",
                "label": "Additional View 4",
                "tab": "image",
                "reveal": "more-views",
            },
            {
                "id": "additional-view-5",
                "kind": "upload",
                "label": "Additional View 5",
                "tab": "image",
                "reveal": "more-views",
            },
            # Sketch tab (Dec 2026, crawl): Title* + sketch upload, no
            # Prompt, no Optional Views.
            {
                "id": "title-sketch",
                "kind": "text",
                "label": "Title",
                "required": True,
                "placeholder": "e.g., Modern living room",
                "tab": "sketch",
            },
            {
                "id": "sketch",
                "kind": "upload",
                "label": "Sketch",
                "tab": "sketch",
            },
            # Shared (all modes, Dec 2026, crawl): Face Count slider
            # 10,000–500,000, default 500,000.
            {
                "id": "face-count",
                "kind": "slider",
                "label": "Face Count",
                "min": 10000,
                "max": 500000,
                "step": 10000,
                "default": 500000,
                "display": "500,000",
                "format": "commas",
                "shared": True,
            },
        ],
        # Shared selects (Dec 2026, crawl): the Model dropdown is the
        # engine — Hunyuan3D 3.1 (multi-view) or Hunyuan3D 3 (sketch).
        # Per-option descriptions cannot render in a <select>.
        # above_tabs: the competitor puts the Model dropdown ABOVE the
        # Text/Image/Sketch tabs (Dec 2026, visual check) — the template
        # renders above_tabs selects before the tabs.
        # settings_heading: the competitor's "Settings" heading above
        # Generate Type (Dec 2026, visual check).
        "settings_heading": "Settings",
        "selects": [
            {
                "id": "engine",
                "label": "Model",
                "options": ["Hunyuan3D 3.1", "Hunyuan3D 3"],
                "shared": True,
                "above_tabs": True,
            },
            {
                "id": "generate-type",
                "label": "Generate Type",
                "options": ["Normal", "Geometry"],
                "shared": True,
            },
        ],
        "toggles": [
            {
                "label": "PBR Materials",
                "hint": "Add realistic materials and textures",
                "default": False,
                "shared": True,
            },
        ],
        # Generate navigates to the studio page, where generation works.
        # Dec 2026, 20:20 IST: target is the studio URL itself — the
        # visible "Open the studio" button is gone, so Generate can no
        # longer click its anchor (tools-v1.js navigates on "/" targets).
        "trigger_buttons": [
            {"label": "Generate ✦", "target": "/ai-3d-model-generator", "primary": True},
        ],
        "modal": None,
        "example_images": None,
        # Dec 27 2026, 00:52 IST (his order): the Image and Sketch
        # uploads open the "Choose an Image" modal too — with Uploads
        # and Designs tabs ONLY, no Examples tab. The modal renders
        # because of this flag, not example_images (still None: the
        # model generator has no example photos). Left / Right /
        # Additional view uploads keep the native picker.
        "choose_image_uploads_only": True,
        "photo_preset": None,
        "slider": None,
        "media": None,
        # NOTE (26 Dec 2026): the crawl has no image rows for this page,
        # so there is no capabilities key. No mode_cards either — the
        # crawl lists no 3-card mode row; the H1 block is followed
        # directly by "Supported AI Models" (SPEC-2026-12-26 section 2).
        # Supported AI Models (26 Dec 2026, crawl): two engine cards,
        # replacing the old six-card "Supported Model Types".
        "customize": {
            "title": "Supported AI Models",
            "items": [
                {"icon": "▣", "title": "Hunyuan3D-2.1",
                 "body": "The open-weights engine for reliable everyday 3D generation — a solid choice for furniture, decor and household objects."},
                {"icon": "✦", "title": "Hunyuan3D 3.1", "tag": "Recommended",
                 "body": "The latest engine — multi-view generation with GLB export and PBR materials, in about 30 seconds."},
            ],
        },
        "why": {
            "title": "Why Use Our AI 3D Model Generator",
            "items": [
                (
                    "Text and Image to 3D",
                    "Start from a written description, a photo, or a "
                    "hand-drawn sketch — each one becomes the same kind of "
                    "3D model.",
                ),
                (
                    "Fast and High-Quality",
                    "Get a detailed model in about 30 seconds, with "
                    "realistic materials and clean geometry.",
                ),
                (
                    "No Software Needed",
                    "Everything runs in the browser — no 3D software to "
                    "install, learn or pay for.",
                ),
                (
                    "Downloadable Files",
                    "Download the result as a GLB file and open it in your "
                    "model viewer or take it into the studio.",
                ),
                (
                    "Rich Model Library",
                    "Furniture, decor, architecture, appliances, outdoor "
                    "pieces and custom objects — model almost anything you "
                    "can describe.",
                ),
                (
                    "High Detail and Accuracy",
                    "Set the face count up to 500,000 for fine detail, and "
                    "add PBR materials so surfaces react to light like the "
                    "real object.",
                ),
            ],
        },
        "steps": {
            "title": "How to Generate AI 3D Models",
            "items": [
                (
                    "Enter a Prompt or Upload an Image",
                    "Write a title and describe the model, or upload a "
                    "photo — or a sketch — of the object you want.",
                ),
                (
                    "Choose Your Settings and Model",
                    "Pick the Hunyuan3D engine, the face count and whether "
                    "to add PBR materials.",
                ),
                (
                    "Generate and Download",
                    "Press Generate, check the turntable preview, then "
                    "download the model from the studio.",
                ),
            ],
        },
        # "Perfect for Every 3D Project" (SPEC-2026-12-26 section 2):
        # a use_cases card grid rendered AFTER the steps.
        "use_cases": {
            "title": "Perfect for Every 3D Project",
            "items": [
                {"title": "Furniture Design",
                 "body": "Model chairs, tables, sofas and storage to check the shape and proportions before anything is built."},
                {"title": "Interior Designers",
                 "body": "Show clients a piece from every angle inside a room concept, instead of a flat catalogue photo."},
                {"title": "Game Development",
                 "body": "Block out props, furniture and set pieces fast, then refine the ones that make the cut."},
                {"title": "Product Prototyping",
                 "body": "Turn an idea into a 3D shape you can rotate and inspect before committing to a prototype."},
                {"title": "E-Commerce",
                 "body": "Give shoppers a model they can turn around, so they can see the product the way it really looks."},
                {"title": "Architects",
                 "body": "Test a building form or a detail early, while the design is still cheap to change."},
            ],
        },
        # Explore cards (Dec 2026, crawl): identical on all six 3D &
        # Visualization pages — copied verbatim from the image-to-video
        # entry in core/workbench_tour.py.
        "explore": {
            "title": "Explore AI Tools for Every Room in Your Home",
            "cards": [
                (
                    "AI Room Design",
                    "Furnish an empty room photo and see how it could look.",
                    "img/3d/living-room-beige-sofa-tv.png", "/features/interior-design",
                ),
                (
                    "Floor Plan Generator",
                    "Generate a measured floor plan from your plot size, rooms and floors.",
                    "img/collections/20x30-house-design.webp", "/features/floor-plan-generator",
                ),
                (
                    "Home Design AI",
                    "Design a whole house with AI — plans, 3D models and room concepts in one place.",
                    "img/3d/living-room-high-angle-curved-sofas.png", "/features/ai-house-design",
                ),
                (
                    "Floor Planner",
                    "Draw and arrange rooms in 3D, then walk through the plan.",
                    "img/collections/2-bhk-house-design.webp", "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "What is an AI 3D Model Generator?",
                "A tool that turns a written description, a photo, or a "
                "sketch into a 3D model you can rotate, inspect and "
                "download. You describe or show the object; the generator "
                "builds the geometry and the materials.",
            ),
            (
                "How accurate are the AI-generated 3D models?",
                "The shape follows your description or photo closely, and "
                "a higher face count shows more detail — but it is a design "
                "reference, not a measured drawing. Confirm dimensions and "
                "details with a professional before building from it.",
            ),
            (
                "What file formats are supported for download?",
                "The studio exports the model as a GLB file, which opens "
                "in most 3D viewers. Uploads accept JPG, PNG and WebP "
                "images.",
            ),
            (
                "Can I use the generated models commercially?",
                "Yes. The models are generated from your own description, "
                "photo or sketch, so you can use them in your projects, "
                "listings and client presentations.",
            ),
            (
                "How long does it take to generate a 3D model?",
                "About 30 seconds with the Hunyuan3D 3.1 engine. A higher "
                "face count or extra views can take a little longer.",
            ),
            (
                "Do I need 3D modeling experience?",
                "No. Describe the model in words, upload a photo, or sketch "
                "it — no 3D software and no modelling skills needed.",
            ),
        ],
        "cta": {
            "title": "Start Creating AI 3D Models Today",
            "primary": {"label": "Create Your 3D Model", "url": "#tool-panel"},
            "secondary": {"label": "Contact Expert", "url": "/contact"},
        },
        "studio_link": "/ai-3d-model-generator",
    },
    "/features/3d-showroom": {
        "hero_title": "Walk Inside Your <span class=\"cap-red\">Designs</span> in 3D",
        "page_title": "3D Showroom",
        "hero_lead": (
            "Upload a room photo or describe a room in words, and watch "
            "it become an immersive 3D world — start from one image, "
            "several images, or text alone. "
            "Free, no login, no signup."
        ),
        "hero_primary_button": "Create Your 3D World",
        "hero_primary_red": True,
        "hero_second_button": ("How It Works", "#how-it-works"),
        # Preview headline (Dec 2026, 18:40 IST screenshot 6): the
        # competitor's is "Walk Through Your 3D Room Design", not
        # "Step Inside Your 3D World".
        "preview_headline": "Walk Through Your 3D Room Design",
        "preview_lead": (
            "Turn a single image or idea into an immersive 3D world you "
            "can walk through and explore."
        ),
        "result_pill": "AI-Generated Result",
        "hero_image": "img/3d/poster-showroom-3d.webp",
        "hero_alt": "3D showroom walkthrough preview",
        "hero_section_image": "img/3d/poster-showroom-3d.webp",
        "hero_section_alt": "3D showroom walkthrough preview",
        "hero_video": "video/3d/showroom-3d.mp4",
        "hero_video_poster": "img/3d/poster-showroom-3d.webp",
        "hero_video_alt": "3D showroom preview",
        # Second copy of the 0:08 video beside the H1 (SPEC-2026-12-26
        # section 3): hero_video is already the preview-column video,
        # so the H1-beside loop uses the existing hero_section_video
        # mechanism, as on image-to-video.
        "hero_section_video": "video/3d/showroom-3d.mp4",
        "hero_section_video_poster": "img/3d/poster-showroom-3d.webp",
        "hero_section_video_alt": "3D showroom preview video",
        "badges": ["Create a 3D Showroom from Images",
                   "Generate Interactive 3D Spaces from Multiple Images",
                   "Create a 3D World Concept from Text"],
        "red_selected": True,  # Dec 2026, visual check G-A: selected states red, not green.
        "tool_switcher": _with_current(TOOL_SWITCHER_3D, "/features/3d-showroom"),
        # Input Method (Dec 2026, 18:40 IST screenshot 6): the tabs carry
        # the label "Input Method" and render as icon+label cards, not
        # plain text tabs — tabs_label + tabs_style="cards" (template).
        "tabs_label": "Input Method",
        "tabs_style": "cards",
        "tabs": [
            ("image", "Image"),
            ("text", "Text"),
            ("multiple", "Multiple"),
        ],
        # NOTE (26 Dec 2026, crawl): no top-level upload strip — the
        # Image and Multiple tabs carry their own upload groups.
        "groups": [
            {
                "id": "image",
                "kind": "upload",
                "label": "Upload image",
                "tab": "image",
            },
            {
                "id": "prompt-image",
                "kind": "notes",
                "label": "Prompt (Optional)",
                "placeholder": "Add details to guide the 3D generation...",
                "tab": "image",
            },
            {
                "id": "prompt-text",
                "kind": "notes",
                "label": "Prompt (Required)",
                "required": True,
                "placeholder": "Add details to guide the 3D generation...",
                "tab": "text",
            },
            {
                "id": "images",
                "kind": "upload",
                "label": "Upload Images",
                "multiple": True,
                "accept_hint": "Up to 4 images • Max 50MB each",
                "tab": "multiple",
            },
            {
                "id": "rebuild",
                "kind": "switch",
                "label": "Rebuild Mode",
                "default": False,
                "tab": "multiple",
            },
            {
                "id": "prompt-multiple",
                "kind": "notes",
                "label": "Prompt (Optional)",
                "placeholder": "Add details to guide the 3D generation...",
                "tab": "multiple",
            },
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        # "Choose an Image" modal (Dec 27 2026): the Showroom upload
        # opened the native file picker directly — no modal on the page
        # — because example_images was None. The WEBP 8 (Set B) in
        # Examples — the same 8 rooms as the competitor's Examples.
        # NOT Image to Video's PNG 8 (those stay on Image to Video
        # only), so the modal renders and the upload boxes
        # open it (tools-v1.js) instead of the folder.
        "example_images": [
            ("img/3d/living-room-grey-sofa-monstera.png",
             "Living room with grey sofa, TV and plants", "Example room 1"),
            ("img/3d/bathroom-white-tub-wood-vanity.png",
             "White bathroom with tub and wood vanity", "Example room 2"),
            ("img/3d/bedroom-minimalist-slatted-bed.png",
             "Minimalist bedroom with slatted bed", "Example room 3"),
            ("img/3d/kitchen-red-blue-cabinets.png",
             "Kitchen with red and blue cabinets", "Example room 4"),
            ("img/3d/living-room-high-angle-curved-sofas.png",
             "Living room from above with curved sofas", "Example room 5"),
            ("img/3d/bedroom-wood-slat-wall.png",
             "Bedroom with wood slat wall", "Example room 6"),
            ("img/3d/kitchen-white-brick-island.png",
             "Kitchen with brick wall and white island", "Example room 7"),
            ("img/3d/bathroom-concrete-tub-skylight.png",
             "Concrete bathroom with freestanding tub and skylight", "Example room 8"),
        ],
        "prompt_template": (
            "Create a 3D world from this input using the {model} "
            "model: {prompt}. Show the room from eye level and keep "
            "the layout as described."
        ),
        "photo_preset": None,
        "slider": None,
        "media": None,
        # "Three Ways to Create Your 3D Showroom" — Dec 2026, 20:34 IST:
        # back to the final alternating text/image rows. The photo_cards
        # grid was a new technique introduced in the 3D build; the rows
        # pattern was already built. Same three ways, same copy, same
        # images — only the layout changes, text/image/text/image.
        "capabilities": {
            "title": "Three Ways to Create Your 3D Showroom",
            "headline": "Three Ways to Create Your 3D <span class=\"cap-red\">Showroom</span>",
            "row_layout": "media",
            "items": [
                ("Create a 3D Showroom from Images",
                 "Upload one photo of a room and step into the 3D world it becomes — the fastest way to explore a space in three dimensions."),
                ("Generate Interactive 3D Spaces from Multiple Images",
                 "Upload up to four photos of the same space to cover more of it — every angle you add fills in more of the world."),
                ("Create a 3D World Concept from Text",
                 "Describe the room in words — its layout, furniture and light — and explore the 3D world it becomes, no photo needed."),
            ],
            "images": [
                ("img/3d/bedroom-living-combo.png",
                 "Create a 3D Showroom from Images", ""),
                ("img/3d/dining-room-navy-chairs.png",
                 "Generate Interactive 3D Spaces from Multiple Images", ""),
                ("img/3d/living-dining-grand-classical.png",
                 "Create a 3D World Concept from Text", ""),
            ],
            "icons": ["sparkle", "scan", "magic-wand"],
        },
        "why": {
            "title": "Experience Your Designs in 3D",
            "items": [
                (
                    "Interactive 3D Exploration",
                    "Move through the room instead of looking at a flat "
                    "photo — explore the space the way a visitor would.",
                ),
                (
                    "Immersive 360° Views",
                    "Look around in every direction from inside the room, "
                    "not just at the one angle the photo was taken from.",
                ),
                (
                    "High-Quality Output",
                    "A clear, detailed walkthrough that shows the furniture, "
                    "the light and the layout as they really sit together.",
                ),
                (
                    "Virtual Reality Ready",
                    "The 3D world is built for immersive viewing — step in "
                    "with a headset when you want the full sense of the "
                    "space.",
                ),
                (
                    "Easy to Use",
                    "Upload a photo or write a few words, pick Mini or Plus, "
                    "and press Generate. No 3D software needed.",
                ),
                (
                    "Share with Anyone",
                    "Send the walkthrough to a client or a builder so they "
                    "see the same space you see.",
                ),
            ],
        },
        "steps": {
            "title": "How to Create an Immersive 3D Showroom",
            "lead": "Create an immersive 3D showroom in four simple steps",
            "items": [
                (
                    "Upload Your Images or Enter a Text Prompt",
                    "Start from a room photo, a written description, or "
                    "several photos of the same space.",
                ),
                (
                    "Select Your Generation Settings",
                    "Choose Mini for a fast result in about 60 seconds, or "
                    "Plus — recommended — for higher quality in about 300 "
                    "seconds.",
                ),
                (
                    "Generate and Explore Your 3D World",
                    "Play the preview and walk through the 3D world — then "
                    "share it or try another photo.",
                ),
            ],
        },
        "explore": {
            "title": "Explore AI Tools for Every Room in Your Home",
            "cards": [
                (
                    "AI Room Design",
                    "Furnish an empty room photo and see how it could look.",
                    "img/3d/living-room-beige-sofa-tv.png",
                    "/features/interior-design",
                ),
                (
                    "Floor Plan Generator",
                    "Generate a measured floor plan from your plot size, rooms and floors.",
                    "img/collections/20x30-house-design.webp",
                    "/features/floor-plan-generator",
                ),
                (
                    "Home Design AI",
                    "Design a whole house with AI — plans, 3D models and room concepts in one place.",
                    "img/3d/living-room-high-angle-curved-sofas.png",
                    "/features/ai-house-design",
                ),
                (
                    "Floor Planner",
                    "Draw and arrange rooms in 3D, then walk through the plan.",
                    "img/collections/2-bhk-house-design.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "What Is a 3D Showroom?",
                "A walkthrough preview that shows a room as a 3D world "
                "you can explore, instead of a flat photo.",
            ),
            (
                "How Long Does It Take to Create a 3D Showroom?",
                "Mini takes about 60 seconds; Plus takes about 300 seconds "
                "for higher quality. The preview on this page plays right "
                "away.",
            ),
            (
                "Can I Create a 3D Showroom from Text Only?",
                "Yes. Choose the Text tab and describe the room — its "
                "layout, furniture and light — with no photo needed.",
            ),
            (
                "What Image Formats Are Supported?",
                "JPG, PNG and WebP images, up to 50MB each — one image, or "
                "up to four images of the same space on the Multiple tab.",
            ),
            (
                "Can I Share My 3D Showroom with Others?",
                "Yes. Share the walkthrough with a client or a builder so "
                "they see the same space you see.",
            ),
            (
                "Is a 3D Showroom the Same as a 360° Photo?",
                "No. A 360° photo shows one viewpoint you can look around "
                "from; a 3D showroom is a world you move through, room by "
                "room.",
            ),
            (
                "Do I Need Special Software to View a 3D Showroom?",
                "No. The walkthrough plays in the browser — no 3D software "
                "and no account needed.",
            ),
        ],
        "cta": {
            "title": "Ready to Walk Inside Your Designs?",
            "primary": {"label": "Create Your 3D World", "url": "#tool-panel"},
            "secondary": {"label": "Contact Expert", "url": "/contact"},
        },
        # Dec 2026, 20:20 IST: Generate navigates to the studio URL
        # directly — the visible "Open the studio" button is gone.
        "trigger_buttons": [
            {"label": "Generate ✦", "target": "/ai-studio", "primary": True},
        ],
        "studio_link": "/ai-studio",
    },
    "/features/floor-plan-to-3d": {
        "hero_title": "Trace your plan, then walk through it in 3D",
        "hero_lead": (
            "Trace measured walls in the Plan Studio and inspect the same "
            "layout as an adjustable 3D preview. The preview shows a split "
            "view — a dimensioned 2D floor plan above and the furnished 3D "
            "interior below, from the same house."
        ),
        "hero_image": "img/real-photos/2d-floor-plan-3d-interior-split-view.jpg",
        "hero_alt": "Split view of a house with a 2D floor plan on top and a 3D interior view below",
        "hero_section_image": "img/feature-4d.webp",
        "hero_section_alt": "4D house model preview",
        "badges": ["Same layout, two views"],
        "panel_title": "Turn your plan into 3D",
        "tabs": None,
        "upload": {
            "label": "Upload a floor plan image to trace",
            "hint": "JPG, PNG or WebP. A clean plan with one known measurement works best.",
        },
        "groups": [
            {
                "id": "view",
                "label": "3D view",
                "options": ["Top view", "Eye-level view", "Dollhouse view"],
                "default": "Dollhouse view",
            },
            {
                "id": "furniture",
                "label": "Furniture",
                "options": ["Show furniture", "Walls only"],
                "default": "Show furniture",
            },
        ],
        "selects": [
            {
                "id": "trace",
                "label": "Trace from",
                "options": ["Measured sketch", "Uploaded plan image", "Blank canvas"],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Trace this floor plan at a known scale and show the same layout "
            "as a 3D preview with {furniture}."
        ),
        "photo_preset": None,
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What floor plan to 3D does",
            "eyebrow": "FLOOR PLAN TO 3D",
            "headline": "Trace your <span class=\"cap-red\">plan</span>, then walk through it",
            "items": [
                (
                    "Trace measured walls",
                    "Set the canvas width to a known measurement, then trace "
                    "the outline and the major partitions at scale.",
                ),
                (
                    "Inspect the same layout in 3D",
                    "Open the 3D preview to compare how the walls and "
                    "furniture fit — the same rooms, seen from above or at "
                    "eye level.",
                ),
                (
                    "Check the fit before furnishing",
                    "See door routes and furniture footprints in the model "
                    "before ordering anything.",
                ),
            ],
            "row_layout": "media",
            # Temporary placeholder (26 Dec 2026): no own images yet —
            # one shared "Photo coming soon" placeholder per row so each
            # renders image+text. Swap the file reference for the real
            # photo when it arrives; nothing else changes.
            "images": [
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
        },
        "why": {
            "title": "Why check a plan in 3D",
            "items": [
                (
                    "A plan hides the height",
                    "Wall lengths look right on paper and wrong in a room. "
                    "The 3D preview shows the volume, not just the outline.",
                ),
                (
                    "Furniture either fits or it does not",
                    "Place the largest pieces first in the model and check "
                    "the door routes before adding smaller items.",
                ),
                (
                    "One layout, checked twice",
                    "The plan and the preview come from the same traced "
                    "geometry, so a mistake shows up in both.",
                ),
                (
                    "Trace from what you have",
                    "A measured sketch, a plan image or a blank canvas all "
                    "lead to the same 3D preview.",
                ),
                (
                    "Free, no login",
                    "Trace a plan and open the 3D preview without an account.",
                ),
                (
                    "A preview with honest limits",
                    "The studio creates a projection of traced geometry. "
                    "Doors, stairs and vertical dimensions need a separate "
                    "check.",
                ),
            ],
        },
        "steps": {
            "title": "How to turn a floor plan into 3D",
            "items": [
                (
                    "Set the scale",
                    "Set the canvas width to a known measurement, then trace "
                    "the outline and major partitions.",
                ),
                (
                    "Open the 3D preview",
                    "Switch to the preview and compare how the walls and "
                    "furniture fit from above or at eye level.",
                ),
                (
                    "Refine the layout",
                    "Move walls and furniture in the plan, then check the "
                    "preview again before exporting.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more 3D tools",
            "cards": [
                (
                    "3D Model Generator",
                    "Turn a brief, a plan or a sketch into a 3D house model.",
                    "img/build-stage-3.webp",
                    "/features/3d-model-generator",
                ),
                (
                    "3D Room Planner",
                    "Arrange furniture inside a model and check the routes.",
                    "img/build-stage-4.webp",
                    "/features/room-planner",
                ),
                (
                    "Floor Plan Generator",
                    "Compare concept layouts from plot size and room count.",
                    "img/collections/3-bhk-house-design.webp",
                    "/features/floor-plan-generator",
                ),
            ],
        },
        "faq": [
            (
                "Is floor plan to 3D free?",
                "Yes. Trace a plan in the Plan Studio and open the 3D "
                "preview without an account or a payment.",
            ),
            (
                "What do I need to trace a plan?",
                "One known measurement to set the scale, then the outline "
                "and the major partitions. A clean plan image helps.",
            ),
            (
                "Is the 3D preview to scale?",
                "It is a projection of the traced geometry at the scale you "
                "set. Confirm doors, stairs and vertical dimensions "
                "separately.",
            ),
            (
                "Can I see furniture in the preview?",
                "Yes — choose to show furniture, or walls only for a "
                "clearer look at the structure.",
            ),
            (
                "Can I use my own floor plan?",
                "Yes — upload a floor plan image to trace, or start from "
                "a brief with plot dimensions. Set the canvas width from "
                "one known measurement before tracing.",
            ),
            (
                "Can I export the result?",
                "The Plan Studio saves the drawing as a project you can "
                "reopen, and the model workflow can export a GLB from the "
                "3D model generator.",
            ),
        ],
        "cta": {
            "title": "Ready to see your plan in 3D?",
            "body": "Trace your walls and open the 3D preview — free, no login.",
            "button": "Try Floor Plan to 3D now",
        },
        "studio_link": None,
    },
    "/features/room-planner": {
        "hero_title": "Plan a room in 3D before moving any furniture",
        "hero_lead": (
            "Choose a base plan, place the largest furniture first, and check "
            "the door routes and walking space in the 3D builder — before "
            "anything is bought or moved. Free, no login, no signup."
        ),
        "hero_image": "img/real-photos/3d-apartment-living-dining-bedrooms.jpg",
        "hero_alt": "3D view of a furnished apartment with living, dining and bedroom areas",
        "hero_section_image": "img/tools/interior-living-room-kitchen-zone.jpg",
        "hero_section_alt": "Living room and kitchen zones in one open plan",
        "badges": ["3D builder"],
        "panel_title": "Plan your room",
        "tabs": None,
        "upload": {
            "label": "Upload a room photo for reference",
            "hint": "Optional. JPG, PNG or WebP — the plan itself is drawn in the builder.",
        },
        "groups": [
            {
                "id": "room",
                "label": "Room",
                "options": [
                    "Living room", "Bedroom", "Kitchen", "Dining room",
                    "Home office", "Kids' room",
                ],
                "default": "Living room",
            },
            {
                "id": "focus",
                "label": "Plan around",
                "options": [
                    "Seating", "Bed and storage", "Dining table",
                    "Work desk", "Play area",
                ],
                "default": "Seating",
            },
        ],
        "selects": [
            {
                "id": "base",
                "label": "Base plan",
                "options": ["Empty room", "Two-bedroom house", "Open plan"],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Plan this {room} in 3D around the {focus}, placing the largest "
            "furniture first and keeping the door routes clear."
        ),
        "photo_preset": None,
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the 3D room planner does",
            "eyebrow": "3D ROOM PLANNER",
            "headline": "Plan a <span class=\"cap-red\">room</span> in 3D before moving any furniture",
            "items": [
                (
                    "Arrange furniture in a model",
                    "Place real-sized furniture inside the room model instead "
                    "of guessing from a flat plan.",
                ),
                (
                    "Compare room access",
                    "Check door routes and walking space as you refine the "
                    "layout, before adding smaller pieces.",
                ),
                (
                    "Start from a base plan",
                    "Choose an empty room or a house plan, then build the "
                    "layout on top of it.",
                ),
            ],
            "row_layout": "media",
            # Temporary placeholder (26 Dec 2026): no own images yet —
            # one shared "Photo coming soon" placeholder per row so each
            # renders image+text. Swap the file reference for the real
            # photo when it arrives; nothing else changes.
            "images": [
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
        },
        "why": {
            "title": "Why plan a room in 3D",
            "items": [
                (
                    "Largest pieces first",
                    "The sofa or the bed decides the room. Place it first "
                    "and the rest follows.",
                ),
                (
                    "Routes you can see",
                    "A plan hides how tight a doorway feels. The model shows "
                    "the walk from the door to the seat.",
                ),
                (
                    "Measure before ordering",
                    "Furniture sizes are checked against the model, so a "
                    "sofa that looks right is also one that fits.",
                ),
                (
                    "Try the layout, then the style",
                    "Get the arrangement right first. Finishes and colours "
                    "come after.",
                ),
                (
                    "Free, no login",
                    "Open the builder and arrange a room without an account.",
                ),
                (
                    "A plan for the whole house",
                    "The same builder holds the plot and the rooms around "
                    "it, so one room's plan fits the house.",
                ),
            ],
        },
        "steps": {
            "title": "How to plan a room in 3D",
            "items": [
                (
                    "Choose a base plan",
                    "Start from an empty room or a house plan, and check the "
                    "room's real measurements first.",
                ),
                (
                    "Place the largest furniture",
                    "Put the biggest piece in first, check the door routes, "
                    "then add smaller accessories.",
                ),
                (
                    "Refine and compare",
                    "Move pieces, compare the walking space, and keep the "
                    "layout that works best.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more 3D tools",
            "cards": [
                (
                    "2D Floor Plan to 3D",
                    "Trace measured walls and inspect the same layout in 3D.",
                    "img/collections/4-bhk-house-design.webp",
                    "/features/floor-plan-to-3d",
                ),
                (
                    "Virtual Staging",
                    "Furnish a vacant room on a photo, for a listing.",
                    "img/tools/interior-bedroom-coffee-book.jpg",
                    "/features/virtual-staging",
                ),
                (
                    "AI Interior Design",
                    "Redesign a room from a photo in a style you choose.",
                    "img/tools/interior-living-room-tv.jpg",
                    "/features/interior-design",
                ),
            ],
        },
        "faq": [
            (
                "Is the 3D room planner free?",
                "Yes. Open the builder and arrange a room without an account "
                "or a payment.",
            ),
            (
                "What should I measure first?",
                "The room's length and width, the door openings and the "
                "largest furniture piece you plan to keep.",
            ),
            (
                "Can I check door swings and clearances?",
                "The planner shows furniture footprints and routes. For "
                "measured door swings and clearance checks, use the Plan "
                "Studio layout review.",
            ),
            (
                "Can I use my own photo?",
                "Yes — upload a room photo for reference, or start from a "
                "base plan. The plan itself is drawn in the builder.",
            ),
            (
                "Does the planner know real product sizes?",
                "No. Measure furniture and opening sizes on site before "
                "ordering, and compare real products against the plan.",
            ),
            (
                "Can I save my layout?",
                "The builder is part of the studio workspace — save the "
                "project there so you can reopen it for revisions.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your room in 3D?",
            "body": "Open the builder and arrange your room — free, no login.",
            "button": "Try Room Planner now",
        },
        "studio_link": "/builder",
    },
    "/features/virtual-staging": {
        "hero_title": "Virtual <span class=\"cap-red\">Staging</span> AI",
        "page_title": "Virtual Staging AI",
        # Hero REMOVED (Dec 2026, owner's order): the hero above the
        # workbench ("Virtual Staging AI" + Start Staging Your Room +
        # How It Works + Before/After slider) was extra — every other
        # section starts with Preview/History then the tools, and the
        # sections below (Transform Your Virtual Staging with AI,
        # Transform Empty Spaces into Stunning Homes) are already
        # perfect. hero_title stays so <title>/summary still read
        # page_title; the hero itself never renders.
        "hide_hero": True,
        # Preview first REVERTED (Dec 2026, owner's order, competitor
        # video): the page renders the standard two-column layout —
        # controls panel on the left, preview on the right — exactly
        # like the other 3D sections and the competitor's Virtual
        # Staging. The 21:48 IST preview-first order is superseded.
        # The template + CSS wb-preview-first rule stays (harmless
        # when unused); this entry simply no longer sets the flag.
        "hero_lead": (
            "Furnish a vacant or dated room on a photo — a sofa, a table, a "
            "rug — while keeping a clear record of the room as it really is. "
            "Free, no login, no signup."
        ),
        "hero_primary_button": "Start Staging Your Room",
        "hero_primary_red": True,
        "hero_second_button": ("How It Works", "#how-it-works"),
        # Preview headline (Dec 2026, 18:40 IST screenshot 8): the
        # competitor heads the preview column "Stage Your Empty Room
        # with AI" — this page had no preview headline at all.
        "preview_headline": "Stage Your Empty Room with AI",
        "preview_lead": (
            "Upload empty room photos to generate furnished virtual "
            "staging designs in over 20 styles"
        ),
        # Hero figure (Dec 2026, visual check): the hero above the
        # workbench is a Before/After pair of the same room (IMG-33/09),
        # not a single static image — hero_slider renders the
        # workbench.slider as a drag slider in the hero figure.
        "hero_slider": True,
        # Hero figure (Dec 2026 crawl): the furnished fireplace room
        # (IMG-09). hero_section_image is left unset on purpose — the
        # template's slider-page rule shows hero_image in the figure,
        # and the old hero images were different staged rooms.
        "hero_image": "img/3d/living-room-fireplace-furnished.png",
        "hero_alt": "The fireplace living room furnished with a leather sofa, green velvet chairs and a bookcase wall",
        "badges": ["Same-room staging"],
        "red_selected": True,  # Dec 2026, visual check G-A: selected states red, not green.
        # Gold pill (Dec 2026, competitor mapping): the preview column
        # shows the "AI-Generated Result" gold pill, like model-gen,
        # showroom and walkthrough. Virtual Staging was the only 3D
        # page without it.
        "result_pill": "AI-Generated Result",
        # Competitor panel fixes (Dec 2026, competitor mapping): the
        # competitor panel has no Operation dropdown and no "Describe
        # the result" box — both are ours-only, so hide them on this
        # page only (the form still needs a mode + prompt carrier, so
        # the template renders hidden inputs for them). Additional
        # Information sits 4th, after Design Style — not 2nd, right
        # after Upload — so the template renders the notes group after
        # the selects. The selected Preview tab stays green, like the
        # other pages (Walkthrough reference) — whichever tab is
        # active stays green.
        "hide_operation": True,
        "hide_prompt_field": True,
        "notes_after_selects": True,
        "tool_switcher": _with_current(TOOL_SWITCHER_3D, "/features/virtual-staging"),
        "tabs": None,
        "upload": {
            "label": "Upload Your Room Image",
            "accept": "image/jpeg,image/png,image/webp",
            # Upload hint (Dec 2026, 18:40 IST screenshot 8): the
            # competitor's is "Images and PDF • Max 50MB", not
            # "JPG, PNG or WebP • Max 50MB".
            "accept_hint": "Images and PDF • Max 50MB",
            "hint": "JPG, PNG or WebP. A level photo from a corner, in daylight, works best.",
        },
        "groups": [
            # Additional Information is a plain textbox (SPEC-2026-12-26
            # section 5) — no toggle, always visible.
            {
                "kind": "notes",
                "id": "additional-info",
                "label": "Additional Information (Optional)",
                "placeholder": "e.g., Add specific requirements, color preferences, or furniture requests...",
            },
        ],
        # Room Type / Design Style are <select>s (Dec 2026 crawl). The
        # Dec 24 comment that selects do not feed the prompt is stale:
        # collectPromptValues in tools-v1.js reads [data-prompt-key],
        # which the template puts on every select, so {room-type} and
        # {design-style} resolve. First option is the selected default.
        # The old Furniture layout group is gone with the crawl panel.
        "selects": [
            {
                "id": "room-type",
                "label": "Room Type",
                "options": [
                    "Living room", "Dining room", "Bedroom", "Bathroom",
                    "Study", "Kitchen", "Home Office", "Meeting room",
                    "Home Theatre", "Reading room", "Library",
                    "Gaming room", "Nursery", "Kids' room", "Teen's room",
                    "Primary bedroom", "Attic", "Sunroom", "Basement",
                    "Hallway", "Balcony", "Terrace", "Patio", "Garage",
                    "Laundry room", "Mudroom", "Pantry", "Walk-in closet",
                    "Foyer", "Family room", "Media room", "Music room",
                    "Art studio", "Craft room", "Gym", "Home gym",
                    "Yoga room", "Workshop", "Storage room", "Guest room",
                    "Master suite", "Playroom", "Pet room", "Wine cellar",
                    "Sauna", "Pool house", "Conservatory", "Greenhouse",
                    "Veranda", "Porch", "Deck", "Courtyard", "Garden",
                    "Outdoor kitchen", "BBQ area", "Fireplace room",
                    "Loft", "Studio apartment", "One-bedroom apartment",
                    "Two-bedroom apartment", "Penthouse", "Villa",
                    "Cabin", "Treehouse", "Tiny house", "Prayer room",
                ],
            },
            {
                "id": "design-style",
                "label": "Design Style",
                "options": [
                    "Scandinavian", "Eclectic", "Modern", "Contemporary",
                    "Transitional", "Mediterranean", "Ikea", "Industrial",
                    "Quiet Luxury", "Kids Room", "Shabby Chic", "Coastal",
                    "Bauhaus", "Bohemian", "Traditional", "Rustic",
                    "Minimalism", "Japandi", "Japanese design",
                    "Modern Arabic", "Traditional Arabic", "Bali",
                    "Tropical", "Asian Decor", "Zen", "Hollywood Regency",
                    "Hollywood Glam", "Minimalist", "Christmas",
                    "Futuristic", "Luxurious", "Midcentury modern",
                    "Biophilic", "Cottage Core", "French Country",
                    "Art Deco", "Art nouveau", "South Western",
                    "Modern Farm House",
                ],
            },
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        # No Number of Views — the crawl's panel has none
        # (SPEC-2026-12-26 section 5). No toggles either: Additional
        # Information is a plain textbox above.
        "preview_actions": ["download", "fullscreen"],
        "modal": None,
        # "Choose an Image" modal (Dec 27 2026): the WEBP 8 (Set B) in
        # Examples — the same 8 rooms as the competitor's Examples.
        # NOT Image to Video's PNG 8 (those stay on Image to Video
        # only) — the pop-up opens on Uploads
        # first, Designs second, Examples last with these 8.
        "example_images": [
            ("img/3d/living-room-grey-sofa-monstera.png",
             "Living room with grey sofa, TV and plants", "Example room 1"),
            ("img/3d/bathroom-white-tub-wood-vanity.png",
             "White bathroom with tub and wood vanity", "Example room 2"),
            ("img/3d/bedroom-minimalist-slatted-bed.png",
             "Minimalist bedroom with slatted bed", "Example room 3"),
            ("img/3d/kitchen-red-blue-cabinets.png",
             "Kitchen with red and blue cabinets", "Example room 4"),
            ("img/3d/living-room-high-angle-curved-sofas.png",
             "Living room from above with curved sofas", "Example room 5"),
            ("img/3d/bedroom-wood-slat-wall.png",
             "Bedroom with wood slat wall", "Example room 6"),
            ("img/3d/kitchen-white-brick-island.png",
             "Kitchen with brick wall and white island", "Example room 7"),
            ("img/3d/bathroom-concrete-tub-skylight.png",
             "Concrete bathroom with freestanding tub and skylight", "Example room 8"),
        ],
        "prompt_template": (
            "Furnish this vacant {room-type} for a listing in "
            "{design-style} style, retaining its existing finishes and "
            "dimensions."
        ),
        "photo_preset": ("visualization", "Virtual staging"),
        "slider": {
            "before": "img/3d/living-room-fireplace-empty.png",
            "after": "img/3d/living-room-fireplace-furnished.png",
            "before_alt": "Empty living room with a stone fireplace, vaulted ceiling and large windows, before staging",
            "after_alt": "The same living room furnished with a leather sofa, green velvet chairs and a bookcase wall",
            "before_label": "Before",
            "after_label": "After",
            "wood_tint": False,
        },
        # "Transform Your Virtual Staging with AI" CTA (Dec 2026,
        # competitor mapping): a proper two-column section — red-keyword
        # H2, body, real buttons, checkmark list, before/after slider
        # on the right. Replaces the interim extra_sliders entry (same
        # H2, body and slider, now rendered by the template's
        # cta_section block). "Free Trial" is dropped (the site dropped
        # all "Free to try" language). The slider reuses the page's own
        # fireplace before/after pair (same as the preview column and
        # the hero figure) — no competitor photo, no new image.
        # "How It Works" is already the hero's second button.
        "cta_section": {
            "title": "Transform Your Virtual Staging with AI",
            "headline": 'Transform Your <span class="cap-red">Virtual Staging</span> with AI',
            "lead": (
                "Professional AI-powered virtual staging tool that "
                "transforms your empty spaces into stunning designs. "
                "Upload your room photos and watch our virtual staging "
                "AI create beautiful, personalized spaces instantly."
            ),
            "primary_button": ("Start Virtual Staging Now \u2192", "#tool-panel"),
            "secondary_button": ("How It Works", "#how-it-works"),
            "checks": ["AI Powered", "Professional Quality"],
            "before": "img/3d/living-room-fireplace-empty.png",
            "after": "img/3d/living-room-fireplace-furnished.png",
            "before_alt": "Empty living room with a stone fireplace, vaulted ceiling and large windows, before staging",
            "after_alt": "The same living room furnished with a leather sofa, green velvet chairs and a bookcase wall",
        },
        "media": None,
        "capabilities": {
            "title": "Transform Empty Spaces into Stunning Homes",
            "eyebrow": "VIRTUAL STAGING",
            "headline": "Transform Empty Spaces into <span class=\"cap-red\">Stunning</span> Homes",
            "items": [
                (
                    "AI-Powered Style Customization",
                    "Pick a room type and a design style — Scandinavian, "
                    "Modern, Japandi and more — and the staging follows "
                    "the style you chose, sized for the room in the photo.",
                ),
                (
                    "Instant Professional Results",
                    "Upload an empty-room photo and get a furnished concept "
                    "to show buyers, without moving furniture or booking "
                    "a photographer.",
                ),
                (
                    "Flexible Room Staging Options",
                    "Stage a living room, bedroom, kitchen or any of 66 "
                    "room types, in the style that fits the listing.",
                ),
            ],
            "bullets": [
                [
                    "66 room types, from living rooms to home offices",
                    "39 design styles, from Scandinavian to Japandi",
                    "Furniture sized for the room in the photo",
                ],
                [
                    "A furnished concept in seconds, not days",
                    "No furniture to move, no photographer to book",
                    "Ready to show buyers right away",
                ],
                [
                    "The same room in a different style in seconds",
                    "Compare concepts before choosing one for the listing",
                    "Keep the unaltered photo alongside the staged one",
                ],
            ],
            "row_layout": "media",
            # One own photo per row (SPEC-2026-12-26 section 5): row 1
            # the empty room with floor-to-ceiling garden windows, row 2
            # the warm living room with the holographic AI UI overlay,
            # row 3 the bright white Scandinavian bedroom. None is the
            # hero or the before/after slider image.
            "images": [
                ("img/3d/empty-room-garden-doors-wide.png",
                 "Empty room with a wood floor and sliding glass doors to a garden",
                 ""),
                ("img/3d/living-room-ar-hologram.png",
                 "Warm living room with a holographic AI interface overlay",
                 ""),
                ("img/3d/bedroom-minimalist-slatted-bed.png",
                 "Bright white Scandinavian bedroom with a slatted wooden bed",
                 ""),
            ],
        },
        "why": {
            "title": "Powerful AI Virtual Staging Capabilities",
            "items": [
                (
                    "Smart Furniture Placement",
                    "Furniture is placed where it fits the room — sized to "
                    "the space, not pasted on top of it.",
                ),
                (
                    "Multiple Design Styles",
                    "Try the same room in Scandinavian, Modern, Japandi and "
                    "36 more styles, and compare the concepts.",
                ),
                (
                    "Room-Specific Staging",
                    "A living room gets seating, a bedroom gets a bed — the "
                    "staging follows the room type you pick.",
                ),
                (
                    "Realistic Results",
                    "The staged room keeps its existing finishes and "
                    "dimensions, so the concept looks like the real room.",
                ),
                (
                    "Fast Processing",
                    "A furnished concept in seconds — no waiting for a "
                    "designer or a photographer.",
                ),
                (
                    "Easy to Use",
                    "Upload an empty-room photo, pick a room type and a "
                    "style, press Generate. No account needed.",
                ),
            ],
        },
        "steps": {
            "title": "How to Use Virtual Staging AI",
            "items": [
                (
                    "Upload Your Empty Room Photo",
                    "Take a level photo of the empty room from a corner, "
                    "in daylight, with the whole room in frame.",
                ),
                (
                    "Choose Your Design Style",
                    "Pick the room type — living room, bedroom, kitchen "
                    "and more — and the design style for the listing.",
                ),
                (
                    "Generate and Download",
                    "Press Generate to see the furnished concept beside "
                    "the original, and download the staged image for the "
                    "listing.",
                ),
            ],
        },
        "explore": {
            # Dec 2026 crawl: the same 4 Explore cards on all six
            # 3D & Visualization pages — copied verbatim from
            # image-to-video (core/workbench_tour.py).
            "title": "Explore AI Tools for Every Room in Your Home",
            "cards": [
                (
                    "AI Room Design",
                    "Furnish an empty room photo and see how it could look.",
                    "img/3d/living-room-beige-sofa-tv.png",
                    "/features/interior-design",
                ),
                (
                    "Floor Plan Generator",
                    "Generate a measured floor plan from your plot size, rooms and floors.",
                    "img/collections/20x30-house-design.webp",
                    "/features/floor-plan-generator",
                ),
                (
                    "Home Design AI",
                    "Design a whole house with AI — plans, 3D models and room concepts in one place.",
                    "img/3d/living-room-high-angle-curved-sofas.png",
                    "/features/ai-house-design",
                ),
                (
                    "Floor Planner",
                    "Draw and arrange rooms in 3D, then walk through the plan.",
                    "img/collections/2-bhk-house-design.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "What Is Virtual Staging AI?",
                "A tool that furnishes a photo of an empty room — a sofa, "
                "a table, a rug — in the style you choose, while keeping "
                "the room's real finishes and dimensions.",
            ),
            (
                "How Does Virtual Staging AI Work?",
                "Upload an empty-room photo, pick the room type and a design "
                "style, add any extra requirements, then press Generate. "
                "The staged concept appears beside the original photo.",
            ),
            (
                "What Types of Rooms Can I Stage?",
                "Any of 66 room types — living rooms, bedrooms, kitchens, "
                "dining rooms, home offices and more.",
            ),
            (
                "Can I Choose Different Design Styles?",
                "Yes — 39 styles, from Scandinavian and Modern to Japandi "
                "and Coastal. Generate the same room in a second style and "
                "compare both against the original.",
            ),
            (
                "How Long Does Virtual Staging Take?",
                "Seconds. Upload the photo, pick a style and press "
                "Generate — the furnished concept appears right away.",
            ),
            (
                "Is Virtual Staging AI Free to Use?",
                "Yes. Upload an empty-room photo and generate a staging "
                "concept without an account or a payment.",
            ),
        ],
        "cta": {
            "title": "Ready to Try Virtual Staging AI?",
            "primary": {"label": "Start Staging Your Room", "url": "#tool-panel"},
            "secondary": {"label": "Contact Expert", "url": "/contact"},
        },
        "studio_link": None,
    },
    "/features/room-perspective-changer": {
        "hero_title": "Change Your Room <span class=\"cap-red\">Perspective</span> in Seconds",
        "page_title": "Room Perspective Changer",
        # Dec 2026, 23:33 IST, owner's order: preview column gets the
        # gold pill + the black bold tagline "Change Your Room
        # Perspective in Seconds" (plain text — the template strips
        # markup, so it renders all black, as he asked). No thin lead
        # text below it — the entry never sets preview_lead.
        "result_pill": "AI-Generated Result",
        "preview_headline": "Change Your Room Perspective in Seconds",
        "hero_lead": (
            "Upload a photo of a room or a house, pick a rotation direction "
            "and an angle, and compare the original view with the new view "
            "side by side."
        ),
        "hero_primary_button": "Change Perspective",
        "hero_primary_red": True,
        "hero_second_button": ("How It Works", "#how-it-works"),
        # Hero figure (SPEC-2026-12-26 section 4): the house exterior
        # front view. The spec names house-model-a-front.png, which does
        # NOT exist in static/img/3d/ — the front view on disk is
        # house-model-a-front-white.png (also the slider's Before image).
        # hero_section_image is left unset on purpose — the template's
        # slider-page rule shows hero_image in the figure.
        "hero_image": "img/3d/house-model-a-front-white.png",
        "hero_alt": "Modern two-storey house, front view",
        "badges": ["Compare two views"],
        "red_selected": True,  # Dec 2026, visual check G-A: selected states red, not green.
        "tool_switcher": _with_current(TOOL_SWITCHER_3D, "/features/room-perspective-changer"),
        "tabs": None,
        "upload": {
            "label": "Upload Your Room Image",
            "accept": "image/jpeg,image/png,image/webp",
            # Upload hint (Dec 2026, 18:40 IST screenshot 7): the
            # competitor's is "Images and PDF • Max 50MB", not
            # "JPG, PNG or WebP • Max 50MB".
            "accept_hint": "Images and PDF • Max 50MB",
            "hint": "JPG, PNG or WebP. A level photo with the whole subject in frame works best.",
        },
        "groups": [
            {
                "id": "rotate",
                "label": "Horizontal Rotation",
                "options": ["Rotate Right", "Rotate Left"],
                "default": "Rotate Right",
            },
            {
                "id": "angle",
                "label": "Rotation Angle",
                "options": ["15°", "30°", "45°", "60°", "90°"],
                "default": "30°",
            },
            {
                # Range slider for the same angle (SPEC-2026-12-26
                # section 4): the pills and the slider CROSS-SYNC —
                # selecting a pill moves the slider and updates the
                # caption, and vice versa. Caption below the slider.
                "id": "angle-slider",
                "kind": "slider",
                "label": "Fine-tune angle",
                "min": 0,
                "max": 90,
                "step": 15,
                "default": 30,
                "display": "30°",
                "format": "degrees",
                "caption": "Rotate Right 30° from the original camera angle",
            },
            {
                "kind": "notes",
                "id": "additional-info",
                "label": "Additional Information",
                "reveal": "additional-info",
                "placeholder": "Tell us anything else about the angle or view...",
            },
        ],
        "selects": [
            {
                "id": "camera-height",
                "label": "Camera Height",
                "options": [
                    "Eye level — natural human view",
                    "Bird's eye — a high, top-down view",
                    "Worm's eye — a low, upward view",
                ],
            },
            {"id": "model", "label": "Model", "options": ["Basic"]},
            {
                "id": "count",
                "label": "Number of Views",
                "options": ["1", "2", "3", "4"],
            },
        ],
        "toggles": [
            {
                "label": "Additional Information",
                "default": False,
                "reveal": "additional-info",
            },
        ],
        "modal": None,
        # "Choose an Image" modal (Dec 27 2026): the four pages get the
        # WEBP 8 (Set B) in Examples — same 8 rooms as the competitor's
        # Examples. NOT Image to Video's PNG 8 (those stay on Image to
        # Video only, Transition + Drone). Room Perspective Changer is
        # the 4th page; its side-by-side Original View carries
        # data-chosen-image (site_section.html) so a pick sets it.
        "example_images": [
            ("img/3d/living-room-grey-sofa-monstera.png",
             "Living room with grey sofa, TV and plants", "Example room 1"),
            ("img/3d/bathroom-white-tub-wood-vanity.png",
             "White bathroom with tub and wood vanity", "Example room 2"),
            ("img/3d/bedroom-minimalist-slatted-bed.png",
             "Minimalist bedroom with slatted bed", "Example room 3"),
            ("img/3d/kitchen-red-blue-cabinets.png",
             "Kitchen with red and blue cabinets", "Example room 4"),
            ("img/3d/living-room-high-angle-curved-sofas.png",
             "Living room from above with curved sofas", "Example room 5"),
            ("img/3d/bedroom-wood-slat-wall.png",
             "Bedroom with wood slat wall", "Example room 6"),
            ("img/3d/kitchen-white-brick-island.png",
             "Kitchen with brick wall and white island", "Example room 7"),
            ("img/3d/bathroom-concrete-tub-skylight.png",
             "Concrete bathroom with freestanding tub and skylight", "Example room 8"),
        ],
        "prompt_template": (
            "Show this photo from a new perspective: {rotate} by {angle} "
            "from the original camera angle, at {camera-height}. Keep the "
            "same house and setting."
        ),
        "photo_preset": None,
        "trigger_buttons": [
            {"label": "Generate ✦", "target": ".wb-studio-link a", "primary": True},
        ],
        "slider": {
            "before": "img/3d/house-model-a-front-white.png",
            "after": "img/3d/house-model-a-34-white.png",
            "before_alt": "Modern two-storey house, front view on a white background",
            "after_alt": "The same house from a three-quarter angle on a white background",
            "before_label": "Original View",
            "after_label": "New View",
            "wood_tint": False,
        },
        "media": None,
        # Preview layout (Dec 2026, 18:40 IST screenshot 7): TWO
        # side-by-side images (Original View / New View) with a circular
        # swap chevron between them — NOT a drag slider. slider_style
        # switches the template's preview rendering (and the thumbnail
        # JS) to that layout.
        "slider_style": "side-by-side",
        # Thumbnails below the preview (Dec 2026, 18:40 IST screenshot
        # 7): Front View (selected) / Left View / Right View / Rear View
        # / 45° Left / 45° Right. Left/right mapped by viewing the
        # images: the glass-gable front faces left in 34-white (camera
        # on the house's right) and right in 34-other-side-white
        # (camera on the left); front-34-white is the 45° view from
        # the right, 34-white-2 the 45° view from the left. The Rear
        # View thumbnail is the rear photo of the example house
        # (house-model-a-rear.png, supplied by him Dec 2026) — a real
        # rear view, never a faked one.
        "slider_thumbs": [
            ("img/3d/house-model-a-front-white.png",
             "Front View",
             "Front view"),
            ("img/3d/house-model-a-34-other-side-white.png",
             "Left View",
             "Left three-quarter view"),
            ("img/3d/house-model-a-34-white.png",
             "Right View",
             "Right three-quarter view"),
            ("img/3d/house-model-a-rear.png",
             "Rear View",
             "Rear view"),
            ("img/3d/house-model-a-34-white-2.png",
             "45° Left",
             "45 degree view from the left"),
            ("img/3d/house-model-a-front-34-white.png",
             "45° Right",
             "45 degree view from the right"),
        ],
        "capabilities": {
            "title": "See Room Perspective Changer in Action",
            "eyebrow": "ROOM PERSPECTIVE CHANGER",
            "headline": "See Room Perspective Changer in <span class=\"cap-red\">Action</span>",
            # Single images, not true before/after pairs — each row shows
            # one view of one room or house.
            "items": [
                (
                    "Smart Perspective Analysis",
                    "The tool reads the depth and layout of your photo, so "
                    "the new view keeps the same room — the same sofa, TV "
                    "wall and plants — seen from an angle the first photo "
                    "never showed.",
                ),
                (
                    "Multiple Room Views",
                    "One room, several viewpoints: compare the front view "
                    "with three-quarter angles and dusk views, and pick the "
                    "one that shows the space best.",
                ),
                (
                    "Instant Perspective Change",
                    "Pick a direction and an angle and the new view appears "
                    "beside the original — the same furniture, a different "
                    "view of how it sits in the room.",
                ),
            ],
            "bullets": [
                [
                    "Reads depth and layout from your photo",
                    "Keeps the same room and furniture in the new view",
                    "Shows angles the first photo never showed",
                ],
                [
                    "Front, three-quarter and dusk views of the same house",
                    "Rotate left or right by 15° to 90°",
                    "Compare views side by side before choosing",
                ],
                [
                    "New view in seconds, no rendering wait",
                    "Same furniture, different viewpoint",
                    "Eye level, bird's eye or worm's eye camera height",
                ],
            ],
            "row_layout": "media",
            "images": [
                ("img/3d/living-room-grey-sofa-monstera.png",
                 "Living room with a grey sofa, TV on a wood stand and monstera plants",
                 ""),
                ("img/3d/living-room-two-beige-sofas.png",
                 "Warm beige living room with two grey sofas",
                 ""),
                ("img/3d/living-room-dark-grey-sectional.png",
                 "Living room with a dark grey sectional and a glass coffee table",
                 ""),
            ],
        },
        "why": {
            "title": "Key Features of Room Perspective Changer",
            "items": [
                (
                    "Multiple View Options",
                    "The same house is shown from the front, from both "
                    "three-quarter angles, and at dusk.",
                ),
                (
                    "Precise Angle Control",
                    "Turn the view a little or a lot — 15°, 30°, 45°, 60° "
                    "or 90° — and see the difference each step makes.",
                ),
                (
                    "Instant Results",
                    "The new view appears beside the original in seconds — "
                    "no render queue, no waiting.",
                ),
                (
                    "Flexible Camera Heights",
                    "Eye level for a natural human view, bird's eye for a "
                    "high top-down view, or worm's eye for a low upward "
                    "view.",
                ),
                (
                    "AI-Powered Accuracy",
                    "The new view keeps the same house and setting — the "
                    "same walls, windows and furniture, from a new angle.",
                ),
                (
                    "No Software Required",
                    "Upload a photo and compare views in the browser — no "
                    "3D software and no account needed.",
                ),
            ],
        },
        "steps": {
            "title": "How It Works",
            "items": [
                (
                    "Upload Your Room Image",
                    "Upload a level photo of the room or house, with the "
                    "whole subject in frame and the light even.",
                ),
                (
                    "Select Your View Angle",
                    "Pick Rotate Right or Rotate Left, set the angle from "
                    "15° to 90°, and choose the camera height — eye level, "
                    "bird's eye or worm's eye.",
                ),
                (
                    "Generate New Perspective",
                    "Press Generate to open the studio with the new view "
                    "beside the original.",
                ),
            ],
        },
        "explore": {
            # Dec 2026 crawl: the same 4 Explore cards on all six
            # 3D & Visualization pages — copied verbatim from
            # image-to-video (core/workbench_tour.py).
            "title": "Explore AI Tools for Every Room in Your Home",
            "cards": [
                (
                    "AI Room Design",
                    "Furnish an empty room photo and see how it could look.",
                    "img/3d/living-room-beige-sofa-tv.png",
                    "/features/interior-design",
                ),
                (
                    "Floor Plan Generator",
                    "Generate a measured floor plan from your plot size, rooms and floors.",
                    "img/collections/20x30-house-design.webp",
                    "/features/floor-plan-generator",
                ),
                (
                    "Home Design AI",
                    "Design a whole house with AI — plans, 3D models and room concepts in one place.",
                    "img/3d/living-room-high-angle-curved-sofas.png",
                    "/features/ai-house-design",
                ),
                (
                    "Floor Planner",
                    "Draw and arrange rooms in 3D, then walk through the plan.",
                    "img/collections/2-bhk-house-design.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "What Is a Room Perspective Changer?",
                "A tool that shows the same house or room from a different "
                "camera angle — rotated left or right by 15° to 90°, at the "
                "camera height you choose — so you can compare the original "
                "view with the new view.",
            ),
            (
                "How Does the Room Perspective Changer Work?",
                "Upload a photo, pick Rotate Right or Rotate Left, set the "
                "angle and the camera height, then press Generate. The new "
                "view appears beside the original — front, left, right, "
                "rear and 45° views of the example house.",
            ),
            (
                "Can I Change the Camera Height?",
                "Yes. Choose eye level for a natural human view, bird's eye "
                "for a high top-down view, or worm's eye for a low upward "
                "view.",
            ),
            (
                "What Image Formats Are Supported?",
                "JPG, PNG and WebP photos, up to 50MB. A level photo with "
                "the whole house or room in frame, taken in daylight, "
                "works best.",
            ),
            (
                "Is the Room Perspective Changer Free to Use?",
                "Yes. Compare the views on this page without an account "
                "or a payment.",
            ),
        ],
        "cta": {
            "title": "Get Started with Room Perspective Changer Free",
            "primary": {"label": "Start Free", "url": "#tool-panel"},
            "secondary": {"label": "Contact Expert", "url": "/contact"},
        },
        "studio_link": "/ai-studio",
    },
    "/features/3d-video-walkthrough": {
        "hero_title": "Real Estate 3D <span class=\"cap-red\">Walkthroughs</span> with AI",
        "page_title": "Real Estate 3D Walkthrough",
        "hero_lead": (
            "Upload property photos or describe the space in words, then "
            "walk through it room by room, the way a buyer would. Free, "
            "no login, no signup."
        ),
        "hero_primary_button": "Create Your 3D Space",
        "hero_primary_red": True,
        "hero_second_button": ("How it Works", "#how-it-works"),
        "preview_headline": "Walk Through Your 3D Property Design",
        "preview_lead": (
            "Turn property images and text descriptions into interactive "
            "3D spaces for real estate visualization."
        ),
        "result_pill": "AI-Generated Result",
        "hero_image": "img/3d/poster-showroom-3d.webp",
        "hero_alt": "3D walkthrough preview of a modern living room at dusk",
        "hero_section_image": "img/3d/poster-showroom-3d.webp",
        "hero_section_alt": "3D walkthrough preview of a modern living room at dusk",
        "hero_video": "video/3d/showroom-3d.mp4",
        "hero_video_poster": "img/3d/poster-showroom-3d.webp",
        "hero_video_alt": "3D walkthrough preview of a modern living room at dusk",
        # Second copy of the 0:08 video beside the H1 (SPEC-2026-12-26
        # section 6): hero_video is already the preview-column video,
        # so the H1-beside loop uses the existing hero_section_video
        # mechanism, as on image-to-video.
        "hero_section_video": "video/3d/showroom-3d.mp4",
        "hero_section_video_poster": "img/3d/poster-showroom-3d.webp",
        "hero_section_video_alt": "3D walkthrough preview video",
        "badges": ["Create a Real Estate 3D Walkthrough from Images",
                   "Generate Interactive 3D Spaces from Multiple Images",
                   "Create a 3D Property Concept from Text"],
        "red_selected": True,  # Dec 2026, visual check G-A: selected states red, not green.
        "tool_switcher": _with_current(TOOL_SWITCHER_3D, "/features/3d-video-walkthrough"),
        # Input Method (Dec 2026, 18:40 IST screenshot 9): the tabs carry
        # the label "Input Method" and render as icon+label cards, not
        # plain text tabs — tabs_label + tabs_style="cards" (template).
        "tabs_label": "Input Method",
        "tabs_style": "cards",
        "tabs": [
            ("image", "Image"),
            ("text", "Text"),
            ("multiple", "Multiple"),
        ],
        # NOTE (26 Dec 2026, crawl): no top-level upload strip — the
        # Image and Multiple tabs carry their own upload groups.
        "groups": [
            {
                "id": "image",
                "kind": "upload",
                "label": "Upload image",
                "tab": "image",
            },
            {
                "id": "prompt-image",
                "kind": "notes",
                "label": "Prompt (Optional)",
                "placeholder": "Add details to guide the 3D generation...",
                "tab": "image",
            },
            {
                "id": "prompt-text",
                "kind": "notes",
                "label": "Prompt (Required)",
                "required": True,
                "placeholder": "Add details to guide the 3D generation...",
                "tab": "text",
            },
            {
                "id": "images",
                "kind": "upload",
                "label": "Upload Images",
                "multiple": True,
                "accept_hint": "Up to 4 images • Max 50MB each",
                "tab": "multiple",
            },
            {
                "id": "rebuild",
                "kind": "switch",
                "label": "Rebuild Mode",
                "default": False,
                "tab": "multiple",
            },
            {
                "id": "prompt-multiple",
                "kind": "notes",
                "label": "Prompt (Optional)",
                "placeholder": "Add details to guide the 3D generation...",
                "tab": "multiple",
            },
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        # "Choose an Image" modal (Dec 27 2026): the WEBP 8 (Set B) in
        # Examples — the same 8 rooms as the competitor's Examples.
        # NOT Image to Video's PNG 8 (those stay on Image to Video
        # only) — the pop-up opens on Uploads
        # first, Designs second, Examples last with these 8.
        "example_images": [
            ("img/3d/living-room-grey-sofa-monstera.png",
             "Living room with grey sofa, TV and plants", "Example room 1"),
            ("img/3d/bathroom-white-tub-wood-vanity.png",
             "White bathroom with tub and wood vanity", "Example room 2"),
            ("img/3d/bedroom-minimalist-slatted-bed.png",
             "Minimalist bedroom with slatted bed", "Example room 3"),
            ("img/3d/kitchen-red-blue-cabinets.png",
             "Kitchen with red and blue cabinets", "Example room 4"),
            ("img/3d/living-room-high-angle-curved-sofas.png",
             "Living room from above with curved sofas", "Example room 5"),
            ("img/3d/bedroom-wood-slat-wall.png",
             "Bedroom with wood slat wall", "Example room 6"),
            ("img/3d/kitchen-white-brick-island.png",
             "Kitchen with brick wall and white island", "Example room 7"),
            ("img/3d/bathroom-concrete-tub-skylight.png",
             "Concrete bathroom with freestanding tub and skylight", "Example room 8"),
        ],
        "prompt_template": (
            "Walk through this property using the {model} "
            "model: {prompt}. Show each room from eye level and keep "
            "the layout as described."
        ),
        "photo_preset": None,
        "slider": None,
        "media": None,
        "mode_cards": {
            "items": [
                {
                    "icon": "▣",
                    "title": "Create a Real Estate 3D Walkthrough from Images",
                    "body": "Upload property photos and walk through the space they show.",
                },
                {
                    "icon": "▦",
                    "title": "Generate Interactive 3D Spaces from Multiple Images",
                    "body": "Upload up to four images of the same property to cover more of it.",
                },
                {
                    "icon": "✎",
                    "title": "Create a 3D Property Concept from Text",
                    "body": "Describe the property in words and walk through the concept.",
                },
            ],
        },
        # "3D Walkthroughs for Real Estate Developers and Designers" —
        # Dec 2026, 20:34 IST: back to the final alternating text/image
        # rows, same reason as the showroom Three Ways above. The
        # "Best for:" line of each card becomes that row's bullet, so
        # the copy stays word for word.
        "capabilities": {
            "title": "3D Walkthroughs for Real Estate Developers and Designers",
            "headline": "3D <span class=\"cap-red\">Walkthroughs</span> for Real Estate Developers and Designers",
            "row_layout": "media",
            "items": [
                ("Visualize Properties Before Construction",
                 "Walk through a property that is not built yet — see the rooms, the light and the layout before construction starts."),
                ("Present Interior Design Concepts to Clients",
                 "Show clients the design as a walkthrough they can look around, instead of a flat render they have to imagine."),
                ("Create More Engaging Property Presentations",
                 "A walkthrough holds a buyer's attention longer than a photo set — they move through the rooms instead of scrolling past them."),
            ],
            "images": [
                ("img/3d/living-room-white-sectional.png",
                 "Visualize Properties Before Construction", ""),
                ("img/3d/apartment-block-exterior.png",
                 "Present Interior Design Concepts to Clients", ""),
                ("img/3d/meeting-room-3d-floor-plan.png",
                 "Create More Engaging Property Presentations", ""),
            ],
            "bullets": [
                ["Best for: real estate developers, property development teams, project planners."],
                ["Best for: interior designers, design studios, client-facing teams."],
                ["Best for: real estate marketing teams, property sales teams, project consultants."],
            ],
            "icons": ["scan", "palette", "lightning"],
        },
        "why": {
            "title": "3D Walkthroughs for Real Estate Marketing and Development",
            "items": [
                (
                    "Explore Different Real Estate Design Directions",
                    "Try another layout, another finish, another light — "
                    "and compare the directions before choosing one.",
                ),
                (
                    "Generate Interactive 3D Spaces from Multiple Images",
                    "Upload up to four images of the same property to cover "
                    "more of it — every angle you add fills in more of the "
                    "space.",
                ),
                (
                    "Visualize Property Design Concepts",
                    "See the concept as a space you can walk through, not "
                    "a flat render you have to imagine.",
                ),
                (
                    "Present Real Estate Projects with Interactive 3D",
                    "Show buyers and clients the project as a walkthrough "
                    "they can look around, instead of a photo set.",
                ),
                (
                    "Use 3D Spaces for Property Presentations",
                    "A walkthrough holds a buyer's attention longer than "
                    "photos — they move through the rooms instead of "
                    "scrolling past them.",
                ),
                (
                    "High-Quality Output",
                    "A clear, detailed walkthrough that shows the rooms, "
                    "the light and the layout as they really sit together.",
                ),
            ],
        },
        "steps": {
            "title": "How to Create 3D Walkthroughs",
            "items": [
                (
                    "Upload Property Images or Enter a Text Prompt",
                    "Start from a property photo, a written description, or "
                    "several photos of the same space.",
                ),
                (
                    "Choose Your Generation Settings",
                    "Choose Mini for a fast result in about 60 seconds, or "
                    "Plus — recommended — for higher quality in about 300 "
                    "seconds.",
                ),
                (
                    "Generate and Explore Your 3D Space",
                    "Play the preview and walk through the 3D space — then "
                    "share it with buyers or try another photo.",
                ),
            ],
        },
        "explore": {
            "title": "Explore AI Tools for Every Room in Your Home",
            "cards": [
                (
                    "AI Room Design",
                    "Furnish an empty room photo and see how it could look.",
                    "img/3d/living-room-beige-sofa-tv.png",
                    "/features/interior-design",
                ),
                (
                    "Floor Plan Generator",
                    "Generate a measured floor plan from your plot size, rooms and floors.",
                    "img/collections/20x30-house-design.webp",
                    "/features/floor-plan-generator",
                ),
                (
                    "Home Design AI",
                    "Design a whole house with AI — plans, 3D models and room concepts in one place.",
                    "img/3d/living-room-high-angle-curved-sofas.png",
                    "/features/ai-house-design",
                ),
                (
                    "Floor Planner",
                    "Draw and arrange rooms in 3D, then walk through the plan.",
                    "img/collections/2-bhk-house-design.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "What Is a Real Estate 3D Walkthrough?",
                "A walkthrough preview that shows a property as a 3D world "
                "you can explore, room by room, instead of flat photos.",
            ),
            (
                "What's the difference between Mini and Plus models?",
                "Mini is the fast option with good quality and takes about "
                "60 seconds. Plus is recommended and gives higher quality; "
                "it takes about 300 seconds.",
            ),
            (
                "How Can I Create a 3D Walkthrough for a Real Estate Project?",
                "Upload a property photo, write a description, or upload up "
                "to four photos of the same space. Choose Mini or Plus, "
                "then press Generate and play the walkthrough.",
            ),
            (
                "Can I Create a 3D Space from Multiple Images?",
                "Yes. On the Multiple tab, upload up to four images of the "
                "same property — every angle you add covers more of the "
                "space.",
            ),
            (
                "Is an Interactive 3D Walkthrough the Same as a 360° Photo?",
                "No. A 360° photo shows one viewpoint you can look around "
                "from; an interactive 3D walkthrough is a space you move "
                "through, room by room.",
            ),
            (
                "How Can Property Developers Use 3D Visualization?",
                "Show off-plan homes to buyers before construction starts, "
                "present design concepts to clients, and make listings "
                "stand out with a walkthrough instead of a photo set.",
            ),
        ],
        "cta": {
            "title": "Ready to Create Your First Interactive 3D Space?",
            "primary": {"label": "Create Your 3D Space", "url": "#tool-panel"},
            "secondary": {"label": "Contact Expert", "url": "/contact"},
        },
        # Dec 2026, 20:20 IST: Generate navigates to the studio URL
        # directly — the visible "Open the studio" button is gone.
        "trigger_buttons": [
            {"label": "Generate ✦", "target": "/ai-studio", "primary": True},
        ],
        "studio_link": "/ai-studio",
    },
}

PAGE_ADDITIONS = {
    "/features/3d-model-generator": {
        "title": "3D Model Generator",
        "summary": (
            "Turn text, images, or sketches into detailed 3D models with "
            "realistic textures, ready to view and download as a GLB file."
        ),
        "sections": (
            (
                "How it works",
                "Describe a model in words, upload a photo, or sketch it. "
                "Pick the Hunyuan3D engine and settings, then generate and "
                "download the GLB.",
            ),
            (
                "What to verify",
                "The model is a design reference. Confirm dimensions and "
                "details with a professional.",
            ),
        ),
        "action": ("Open the 3D model generator", "/ai-3d-model-generator"),
        "image": "builder-preview.webp",
        "alt": "3D house builder showing a furnished layout",
        "related": ("/features/floor-plan-to-3d", "/features/room-planner", "/features/virtual-staging"),
        "kind": "feature",
    },
    "/features/3d-showroom": {
        "title": "3D Showroom",
        "summary": (
            "Step into a 3D world built from a room photo, a description, "
            "or up to four images of the same space."
        ),
        "sections": (
            (
                "How it works",
                "Upload a room photo, write a description, or upload several "
                "photos. Choose Mini for speed or Plus for higher quality, "
                "then play the walkthrough preview.",
            ),
            (
                "What to verify",
                "The page shows a walkthrough preview of a room design. It "
                "does not build a 3D model of your photo on the server.",
            ),
        ),
        "action": ("Open the 3D showroom", "/features/3d-showroom"),
        "image": "3d/poster-showroom-3d.webp",
        "alt": "Modern living room at dusk, shown as a 3D walkthrough preview",
        "related": ("/features/3d-model-generator", "/features/virtual-staging", "/features/floor-plan-to-3d"),
        "kind": "feature",
    },
    "/features/floor-plan-to-3d": {
        "title": "2D Floor Plan to 3D",
        "summary": (
            "Trace measured walls in the Plan Studio and inspect the same "
            "layout as an adjustable 3D preview."
        ),
        "sections": (
            (
                "How it works",
                "Set the canvas width to a known measurement. Trace the "
                "outline and major partitions. Open the 3D preview to compare "
                "how the walls and furniture fit.",
            ),
            (
                "What to verify",
                "The studio creates a projection of traced geometry. Confirm "
                "doors, stairs and vertical dimensions separately.",
            ),
        ),
        "action": ("Open the 3D preview", "/design-studio/#studioPreview"),
        "image": "real-photos/2d-floor-plan-3d-interior-split-view.jpg",
        "alt": "Split view of a house with a 2D floor plan on top and a 3D interior view below",
        "related": ("/features/3d-model-generator", "/features/room-planner", "/features/floor-plan-generator"),
        "kind": "feature",
    },
    "/features/room-planner": {
        "title": "3D Room Planner",
        "summary": (
            "Arrange furniture inside a model and compare room access as you "
            "refine the layout."
        ),
        "sections": (
            (
                "How it works",
                "Choose a base plan and place the largest furniture first. "
                "Check door routes and adjust before adding smaller accessories.",
            ),
            (
                "What to verify",
                "Measure furniture and opening sizes on site before ordering.",
            ),
        ),
        "action": ("Open the room planner", "/builder"),
        "image": "builder-preview.webp",
        "alt": "3D house builder showing a furnished layout",
        "related": ("/features/floor-plan-to-3d", "/features/virtual-staging", "/features/interior-design"),
        "kind": "feature",
    },
    "/features/virtual-staging": {
        "title": "Virtual Staging AI",
        "summary": (
            "Explore furniture layouts for a vacant or dated room while "
            "keeping a clear record of its current condition."
        ),
        "sections": (
            (
                "How it works",
                "Photograph the empty room, measure its usable width and "
                "specify the furniture you want. Compare a sofa and chair "
                "arrangement with a smaller seating layout.",
            ),
            (
                "What to verify",
                "Disclose virtual staging on listings and retain an unaltered "
                "photo. Confirm furniture dimensions in person.",
            ),
        ),
        "action": ("Open the staging workflow", "/features/virtual-staging"),
        "image": "features/interior-design-after-1200.webp",
        "alt": "Virtually staged living room with a sofa, table and rug",
        "related": ("/features/interior-design", "/features/declutter-empty-room", "/features/room-planner"),
        "kind": "feature",
    },
    "/features/room-perspective-changer": {
        "title": "Room Perspective Changer",
        "summary": (
            "Compare a room or house photo from a new camera angle — rotate "
            "left or right and check the view side by side."
        ),
        "sections": (
            (
                "How it works",
                "Upload a photo, pick a rotation direction and an angle, "
                "then compare the original view with the new view.",
            ),
            (
                "What to verify",
                "The page shows the original view beside a new view of the "
                "example house. It does not rebuild your photo from a new "
                "angle on the server.",
            ),
        ),
        "action": ("Open the perspective changer", "/features/room-perspective-changer"),
        "image": "3d/house-model-a-front-dusk.png",
        "alt": "Modern two-storey house, front view at dusk",
        "related": ("/features/3d-model-generator", "/features/3d-showroom", "/features/virtual-staging"),
        "kind": "feature",
    },
    "/features/3d-video-walkthrough": {
        "title": "Real Estate 3D Walkthrough",
        "summary": (
            "Walk buyers through a property in 3D — from photos or a "
            "description, room by room, before construction starts."
        ),
        "sections": (
            (
                "How it works",
                "Upload property photos, write a description, or upload "
                "several photos. Choose Mini for speed or Plus for higher "
                "quality, then play the walkthrough preview.",
            ),
            (
                "What to verify",
                "The page shows a walkthrough preview of a property design. "
                "It does not build a 3D model of your photos on the server.",
            ),
        ),
        "action": ("Open the 3D walkthrough", "/features/3d-video-walkthrough"),
        "image": "3d/poster-showroom-3d.webp",
        "alt": "Modern living room at dusk, shown as a 3D walkthrough preview",
        "related": ("/features/3d-showroom", "/features/3d-model-generator", "/features/floor-plan-to-3d"),
        "kind": "feature",
    },
}

ALIASES_ADD = {
    "/features/room-photo-to-video": "/features/image-to-video",
    "/features/tools/video-planning-guide": "/resources/guides/video-planning",
    # Root alias for the rebuilt 3D model generator page.
    "/3d-model-generator": "/features/3d-model-generator",
}

# The virtual-staging before/after pair is already registered in
# COMPARISON_IMAGES (key "interior-design"), and no other page in this
# file introduces a new before/after pair, so there is nothing to add.
COMPARISON_ADD = {}

# No legacy-label corrections needed: "3D model generator" already resolves
# through STUDIO_DESTINATIONS to the live /ai-3d-model-generator,
# "Home construction film" to the homepage film section /#buildModel
# "Floor plan to 3D" and "Plan visualizer" to the live
# /features/floor-plan-to-3d, and "Video planning guide" to the live
# /resources/guides/video-planning.
MENU_FIXES = []

# No new images needed: every image referenced here already exists in the
# site tree (verified 2026-12-24).
IMAGES_NEEDED = []
