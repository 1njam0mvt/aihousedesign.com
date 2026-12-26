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

WORKBENCH = {
    "/features/3d-model-generator": {
        "hero_title": "Turn a brief, a plan or a sketch into a 3D house model",
        "hero_lead": (
            "Write a house brief, upload a floor plan or trace a sketch, and "
            "the studio builds a house massing model you can rotate in the "
            "browser, check floor by floor, and download as a GLB file. "
            "Free, no login, no signup."
        ),
        "hero_image": "img/builder-preview.webp",
        "hero_alt": "3D house builder showing a furnished layout",
        "hero_section_image": "img/feature-3d.webp",
        "hero_section_alt": "3D house model",
        "badges": ["Free to try", "No signup", "GLB export"],
        "panel_title": "Generate your 3D model",
        "tabs": [
            ("text-to-3d", "Text to 3D"),
            ("image-to-3d", "Image to 3D"),
            ("sketch-to-3d", "Sketch to 3D"),
        ],
        "upload": {
            "label": "Upload a floor plan or sketch",
            "hint": "For Image to 3D and Sketch to 3D: an overhead drawing or plan image works best. Perspective photos need a separate reconstruction workflow.",
        },
        "groups": [
            {
                "id": "model",
                "label": "Model",
                "options": [
                    "House massing", "Single-storey house",
                    "Two-storey house", "Duplex",
                ],
                "default": "House massing",
            },
            {
                "id": "faces",
                "label": "Face count",
                "options": [
                    "Low — fast preview", "Medium", "High — detailed",
                ],
                "default": "Medium",
            },
            {
                "id": "pbr",
                "label": "Materials (PBR)",
                "options": ["PBR on", "PBR off"],
                "default": "PBR on",
            },
        ],
        "selects": [
            {
                "id": "input",
                "label": "Start from",
                "options": [
                    "Written brief", "Uploaded floor plan",
                    "Traced sketch",
                ],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Generate a {model} from this brief: {prompt}. Build the room "
            "volumes from the floor plan, keep the reported plot dimensions, "
            "and prepare a GLB export."
        ),
        "photo_preset": None,
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the 3D model generator does",
            "eyebrow": "3D MODEL GENERATOR",
            "headline": "Turn a brief into a 3D house <span class=\"cap-red\">model</span>",
            "items": [
                (
                    "Three ways to start",
                    "Write a brief with plot size, rooms and floors; upload "
                    "a floor plan; or trace a sketch. Each one becomes the "
                    "same kind of massing model.",
                ),
                (
                    "Rotate and check the massing",
                    "Turn the model around, compare the relative heights and "
                    "the stacked floor footprints, and open the floor plan "
                    "for room names and dimensions.",
                ),
                (
                    "Export the geometry as GLB",
                    "Download the GLB and open it in your model viewer. The "
                    "coordinates are in metres — use it as an early massing "
                    "reference.",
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
            "title": "Why start a design as a 3D model",
            "items": [
                (
                    "Massing before materials",
                    "Heights, footprints and stacked floors are the decisions "
                    "that are expensive to change later. See them first.",
                ),
                (
                    "A brief you can compare",
                    "Generate a single-storey option from the same brief and "
                    "compare the reported plot dimensions and building "
                    "heights side by side.",
                ),
                (
                    "From plan to model, one step",
                    "The model is built from the same floor plan, so the "
                    "rooms in the plan and the volumes in the model agree.",
                ),
                (
                    "Face count you control",
                    "A low face count previews fast; a high count shows more "
                    "detail. Pick what the step needs.",
                ),
                (
                    "Free, no login",
                    "Generate a massing model and export the GLB without an "
                    "account or a payment.",
                ),
                (
                    "An honest export",
                    "The GLB holds room volumes from the generated plan or "
                    "wall volumes extruded from an overhead drawing — an "
                    "early reference, not a finished building.",
                ),
            ],
        },
        "steps": {
            "title": "How to generate a 3D house model",
            "items": [
                (
                    "Write a house brief",
                    "Enter the plot width and depth in feet, room count, "
                    "facing and number of floors — or upload a plan or "
                    "sketch instead.",
                ),
                (
                    "Check the massing",
                    "Rotate the concept and inspect the relative heights and "
                    "stacked floor footprints. Open the floor plan for room "
                    "names and dimensions.",
                ),
                (
                    "Export the geometry",
                    "Download the GLB and import it into your model viewer. "
                    "Use the export as an early massing reference.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more 3D tools",
            "cards": [
                (
                    "2D Floor Plan to 3D",
                    "Trace measured walls and inspect the same layout in 3D.",
                    "img/collections/2-bhk-house-design.webp",
                    "/features/floor-plan-to-3d",
                ),
                (
                    "3D Room Planner",
                    "Arrange furniture inside a model and check the routes.",
                    "img/build-stage-2.webp",
                    "/features/room-planner",
                ),
                (
                    "Virtual Staging",
                    "Furnish a vacant room on a photo, for a listing.",
                    "img/tools/interior-bedroom-throw-pillow.jpg",
                    "/features/virtual-staging",
                ),
            ],
        },
        "faq": [
            (
                "Is the 3D model generator free?",
                "Yes. Generate a house massing model and export the GLB "
                "without an account, a payment or any credits.",
            ),
            (
                "What geometry is in the GLB?",
                "Room volumes from the generated floor plan, or wall volumes "
                "extruded from an uploaded overhead drawing.",
            ),
            (
                "Can I use a photo of a house as the input?",
                "Perspective photos need a separate reconstruction workflow. "
                "Use an overhead drawing or a floor plan image for Image to "
                "3D, or trace the sketch for Sketch to 3D.",
            ),
            (
                "What does the face count change?",
                "How detailed the model geometry is. Low previews fast; high "
                "shows more detail. It does not change the rooms or the "
                "dimensions.",
            ),
            (
                "What is PBR?",
                "Physically based rendering: materials that react to light "
                "the way real surfaces do. Turn it off for a plain, faster "
                "preview.",
            ),
            (
                "Is the model ready to build from?",
                "No. It is an early massing reference. The plan and geometry "
                "are for early design — confirm structure, services and "
                "dimensions with a professional.",
            ),
        ],
        "cta": {
            "title": "Ready to see your house in 3D?",
            "body": "Write a brief and generate a massing model — free, no login.",
            "button": "Try 3D Model Generator now",
        },
        "studio_link": "/ai-3d-model-generator",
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
        "badges": ["Free to try", "No signup", "Same layout, two views"],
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
        "badges": ["Free to try", "No signup", "3D builder"],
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
        "hero_title": "Show buyers what a vacant room could look like",
        "hero_lead": (
            "Furnish a vacant or dated room on a photo — a sofa, a table, a "
            "rug — while keeping a clear record of the room as it really is. "
            "Free, no login, no signup."
        ),
        "hero_image": "img/tools/interior-staged-living-room-neutral.jpg",
        "hero_alt": "Staged living room with a grey sofa, wooden sideboard and TV unit",
        "hero_section_image": "img/tools/interior-living-room-grey-sofa.jpg",
        "hero_section_alt": "Staged living room with a grey sofa",
        "badges": ["Free to try", "No signup", "Same-room staging"],
        "panel_title": "Stage your room",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of the empty room",
            "hint": "JPG, PNG or WebP. A level photo from a corner, in daylight, works best.",
        },
        "groups": [
            {
                # Room was a <select> before (24 Dec 2026): selects do not
                # feed the prompt — server values come from group defaults
                # only, and tools-v1.js reads [data-opt-group] only — so
                # {room} resolved to "" server-side ("Furnish this vacant
                #  for a listing...") and to a literal "{room}" in the
                # browser after any picker click. As a group it resolves
                # both places; the panel shows chips instead of a dropdown.
                "id": "room",
                "label": "Room",
                "options": ["Living room", "Bedroom", "Dining room", "Home office"],
                "default": "Living room",
            },
            {
                "id": "style",
                "label": "Staging style",
                "options": [
                    "Modern", "Japandi", "Scandinavian", "Minimalist",
                    "Contemporary", "Coastal",
                ],
                "default": "Japandi",
            },
            {
                "id": "layout",
                "label": "Furniture layout",
                "options": [
                    "Sofa and chairs", "Smaller seating layout",
                    "Dining set", "Bed and side tables",
                ],
                "default": "Sofa and chairs",
            },
        ],
        "selects": [],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Furnish this vacant {room} for a listing in {style} style with "
            "a {layout}, retaining its existing finishes and dimensions."
        ),
        "photo_preset": ("visualization", "Virtual staging"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What virtual staging does",
            "eyebrow": "VIRTUAL STAGING",
            "headline": "Show buyers what a vacant <span class=\"cap-red\">room</span> could look like",
            "items": [
                (
                    "Furnish a vacant room",
                    "Add a sofa, chairs, a table and a rug to an empty room "
                    "photo, sized for the space that is actually there.",
                ),
                (
                    "Compare two layouts",
                    "A full seating arrangement and a smaller layout look "
                    "very different in the same room. Try both.",
                ),
                (
                    "Keep the record straight",
                    "The original photo stays untouched alongside the staged "
                    "concept, so buyers see both.",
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
            "title": "Why stage a room virtually",
            "items": [
                (
                    "Buyers need scale",
                    "An empty room gives no sense of size. Furniture shows "
                    "what fits and where people would sit.",
                ),
                (
                    "Cheaper than moving furniture",
                    "A staged photo costs nothing to try, and the room stays "
                    "empty for viewings.",
                ),
                (
                    "Two layouts, one photo",
                    "Compare a sofa-and-chair arrangement with a smaller "
                    "seating layout before choosing one for the listing.",
                ),
                (
                    "Disclose it honestly",
                    "Label the staged image as virtual staging and keep the "
                    "unaltered photo with it.",
                ),
                (
                    "Free, no login",
                    "Upload an empty-room photo and stage it without an "
                    "account.",
                ),
                (
                    "Dimensions still matter",
                    "Confirm furniture dimensions in person — a staged photo "
                    "shows the idea, not the measurements.",
                ),
            ],
        },
        "steps": {
            "title": "How to stage a room virtually",
            "items": [
                (
                    "Photograph the empty room",
                    "Take a level photo from a corner in daylight, and "
                    "measure the usable width of the room.",
                ),
                (
                    "Pick a style and layout",
                    "Choose the staging style and the furniture arrangement "
                    "you want to show.",
                ),
                (
                    "Generate and disclose",
                    "Generate the concept, keep the original photo, and label "
                    "the staged image as virtual staging when you share it.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more tools for the room",
            "cards": [
                (
                    "AI Interior Design",
                    "Redesign the room first, then stage the result.",
                    "img/tools/interior-living-room-plant-filled.jpg",
                    "/features/interior-design",
                ),
                (
                    "Declutter & Empty Room",
                    "Remove furniture and clutter to see the empty room.",
                    "img/tools/interior-bathroom-black-white.jpg",
                    "/features/declutter-empty-room",
                ),
                (
                    "3D Room Planner",
                    "Arrange the staged furniture in a model and check the routes.",
                    "img/build-stage-5.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "Is virtual staging free?",
                "Yes. Upload an empty-room photo and generate a staging "
                "concept without an account or a payment.",
            ),
            (
                "What photo works best?",
                "A level photo from a corner in daylight, with the whole "
                "room in frame and the usable width measured.",
            ),
            (
                "Must I say the photo is staged?",
                "Yes. Disclose virtual staging on listings and keep the "
                "unaltered photo alongside it.",
            ),
            (
                "Can I compare two furniture layouts?",
                "Yes — generate one layout, then a second with a different "
                "arrangement, and compare both against the original photo.",
            ),
            (
                "Are the furniture sizes real?",
                "No. The staged image is a concept. Confirm furniture "
                "dimensions in person before buying.",
            ),
            (
                "Is there a staging video on this page?",
                # Dec 2026 preview-fit fix — the old answer claimed a
                # furnishing-transition video and a slider above; neither
                # exists on this page (slider is None, the old video file
                # is broken and unreferenced). The comparison here is
                # between two still photos.
                "No. There is no video on this page — the comparison is "
                "between two still photos: your empty room and the staged "
                "concept. Upload a photo, pick a style and layout, and "
                "press Generate to see the furnished concept beside the "
                "original.",
            ),
        ],
        "cta": {
            "title": "Ready to stage your vacant room?",
            "body": "Upload a photo of the empty room and try a staging idea — free, no login.",
            "button": "Try Virtual Staging now",
        },
        "studio_link": None,
    },
    "/features/3d-video-walkthrough": {
        "hero_title": "Watch a house being built, then plan your walkthrough",
        "hero_lead": (
            "This page holds the Courtyard House construction film — six "
            "stages, from the first work on site to the finished house — and "
            "a way to plan a camera route for a design presentation. Free, "
            "no login, no signup."
        ),
        "hero_image": "img/real-photos/modern-glass-two-storey-house-cutaway.jpg",
        "hero_alt": "Cutaway view of a modern two-storey glass house",
        "hero_section_image": "img/real-photos/two-storey-dollhouse-house-bedrooms-living.jpg",
        "hero_section_alt": "Two-storey dollhouse view of a house",
        "badges": ["Free to try", "No signup", "Six-stage film"],
        "panel_title": "Plan your walkthrough route",
        "tabs": None,
        "upload": None,
        "groups": [
            {
                "id": "route-stop",
                "label": "Route stop",
                "options": ["Entrance view", "Connecting view", "Destination"],
                "default": "Entrance view",
            },
            {
                "id": "eye-height",
                "label": "Camera height",
                "options": ["Eye level", "Slightly above", "Top view"],
                "default": "Eye level",
            },
        ],
        "selects": [
            {
                "id": "rooms",
                "label": "Rooms on the route",
                "options": ["One room", "Two rooms", "Whole house"],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Plan a walkthrough route with an {route-stop} at {eye-height}, "
            "labelling the room shown at each stop."
        ),
        "photo_preset": None,
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the walkthrough page gives you",
            "eyebrow": "3D VIDEO WALKTHROUGH",
            "headline": "Watch a house being built, then plan your <span class=\"cap-red\">walkthrough</span>",
            "items": [
                (
                    "A six-stage construction film",
                    "Watch the Courtyard House go from the first stage on site to the finished house, in the construction film.",
                ),
                (
                    "A camera route to plan",
                    "Choose an entrance view, a connecting view and a "
                    "destination, and label the room at each stop.",
                ),
                (
                    "One eye height, all the way",
                    "Keep the same eye height at every stop so the "
                    "presentation feels like one walk, not separate photos.",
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
            "title": "Why plan the route before presenting",
            "items": [
                (
                    "A walkthrough needs an order",
                    "Entrance, connection, destination — without that order "
                    "the viewer does not know where they are.",
                ),
                (
                    "Label every stop",
                    "Name the room at each stop so the presentation can be "
                    "followed without a narrator.",
                ),
                (
                    "The film shows the process",
                    "Six stages of real construction work explain what a "
                    "still render cannot: the order things happen in.",
                ),
                (
                    "Same height, same walk",
                    "A steady eye height keeps the route believable from the "
                    "first frame to the last.",
                ),
                (
                    "Free, no login",
                    "Watch the film and plan a route without an account.",
                ),
                (
                    "Honest about the limits",
                    "The site has a construction film and interactive "
                    "models. Custom video generation and timed video exports "
                    "are unavailable.",
                ),
            ],
        },
        "steps": {
            "title": "How to plan a walkthrough",
            "items": [
                (
                    "Watch the six stages",
                    "Watch the Courtyard House film through once, noting "
                    "how each stage follows the last.",
                ),
                (
                    "Pick your three stops",
                    "Choose an entrance view, a connecting view and a "
                    "destination, and label the room at each stop.",
                ),
                (
                    "Keep one eye height",
                    "Use the same eye height at every stop when preparing "
                    "your presentation.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more 3D tools",
            "cards": [
                (
                    "3D Model Generator",
                    "Turn a brief, a plan or a sketch into a 3D house model.",
                    "img/build-stage-6.webp",
                    "/features/3d-model-generator",
                ),
                (
                    "2D Floor Plan to 3D",
                    "Trace measured walls and inspect the same layout in 3D.",
                    "img/collections/20x30-house-design.webp",
                    "/features/floor-plan-to-3d",
                ),
                (
                    "3D Room Planner",
                    "Arrange furniture inside a model and check the routes.",
                    "img/feature-3d.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "Is the construction film free to watch?",
                "Yes. The six-stage Courtyard House film plays on this page "
                "without an account or a payment.",
            ),
            (
                "What does the film show?",
                "The Courtyard House being built in six stages, from the "
                "first work on site to the finished house.",
            ),
            (
                "Can I generate my own walkthrough video here?",
                "No. The site has the construction film and interactive "
                "models. Custom video generation and timed video exports "
                "are unavailable.",
            ),
            (
                "How do I plan a camera route?",
                "Pick an entrance view, a connecting view and a destination, "
                "label the room at each stop, and keep the same eye height "
                "throughout.",
            ),
            (
                "What is a connecting view for?",
                "It links the entrance to the destination — a hallway, a "
                "stair or a room passed through — so the walk feels "
                "continuous.",
            ),
            (
                "Can I use this for a client presentation?",
                "Yes. A labelled route with a steady eye height is a clear "
                "way to present a design, even without a generated video.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your walkthrough?",
            "body": "Watch the six-stage film and plan your route — free, no login.",
            "button": "Plan a walkthrough now",
        },
        "studio_link": None,
    },
}

PAGE_ADDITIONS = {
    "/features/3d-model-generator": {
        "title": "AI 3D Model Generator",
        "summary": (
            "Turn a brief, a floor plan or a sketch into a 3D house massing "
            "model you can rotate in the browser and download as a GLB file."
        ),
        "sections": (
            (
                "How it works",
                "Write a house brief, upload a floor plan or trace a sketch. "
                "Rotate the model, check the stacked floors, and export the GLB.",
            ),
            (
                "What to verify",
                "The model is an early massing reference. Confirm structure, "
                "services and dimensions with a professional.",
            ),
        ),
        "action": ("Open the 3D model generator", "/ai-3d-model-generator"),
        "image": "builder-preview.webp",
        "alt": "3D house builder showing a furnished layout",
        "related": ("/features/floor-plan-to-3d", "/features/room-planner", "/features/virtual-staging"),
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
        "title": "AI Virtual Staging",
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
    "/features/3d-video-walkthrough": {
        "title": "3D Walkthrough Planning",
        "summary": (
            "Watch an original six-stage construction film and plan a camera "
            "route for a design presentation."
        ),
        "sections": (
            (
                "How it works",
                "Choose an entrance view, a connecting view and a destination. "
                "Label the room shown at each stop and use the same eye height "
                "when preparing your presentation.",
            ),
            (
                "What to verify",
                "The site has a construction film and interactive models. "
                "Custom video generation and timed video exports are unavailable.",
            ),
        ),
        "action": ("Watch the construction film", "/features/3d-video-walkthrough"),
        "image": "builder-preview.webp",
        "alt": "3D house builder showing a furnished layout",
        "related": ("/features/3d-model-generator", "/features/floor-plan-to-3d", "/features/room-planner"),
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
# "Home construction film" to the live /features/3d-video-walkthrough,
# "Floor plan to 3D" and "Plan visualizer" to the live
# /features/floor-plan-to-3d, and "Video planning guide" to the live
# /resources/guides/video-planning.
MENU_FIXES = []

# No new images needed: every image referenced here already exists in the
# site tree (verified 2026-12-24).
IMAGES_NEEDED = []
