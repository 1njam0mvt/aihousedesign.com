"""Section 5 — Floor Plans workbench data (rebuild 2026-12-24).

Pure data only: no imports, no side effects. Parent merges these dicts
into core/site_sections.py and renders them via templates/site_section.html.

Slider honesty: there is NO true same-room before/after plan pair in the
tree (static/img/features/ holds only interior-design, exterior-design and
image-enhancement pairs; the plan images in static/img/real-photos/ are
single views or composites). Every entry below therefore uses slider None
and says so in its own note/report — no two different plans are ever
presented as a before/after pair.

photo_preset is None on every plan page: no PHOTO_TASKS entry covers floor
plans, so there is no photo preset to wire. The panel on these pages is a
brief builder (plot, rooms, floors, facing); its Generate action is the
studio_link / the page action, i.e. the real Plan Studio or studio tool —
NOT the Pollinations photo form. The parent template must not render a
photo Generate form for a page whose photo_preset is None.
"""

WORKBENCH = {
    "/features/floor-plan-generator": {
        "hero_title": "AI Floor Plan Generator",
        "hero_lead": (
            "Start with your plot size, room count and facing direction, then "
            "compare concept layouts for the same footprint before you commit "
            "to an arrangement. Free, no login, no signup."
        ),
        "hero_image": "img/real-photos/2d-floor-plan-two-bedroom-house.jpg",
        "hero_alt": "Two-bedroom plan with labelled spaces",
        "hero_section_image": "img/tools/floor-plan-duplex-1395-sqft.jpg",
        "hero_section_alt": "Duplex floor plan, 1395 sq ft",
        "badges": ["Free", "No login", "Measured concept"],
        "panel_title": "Build your floor plan brief",
        "tabs": None,
        "upload": {
            "label": "Upload a reference plan or sketch (optional)",
            "hint": "A photo or scan of an existing sketch helps you compare the generated concept against what you already have. The brief works without one.",
        },
        "groups": [
            {"id": "plot_size", "label": "Plot size", "options": ["30 × 40 ft", "40 × 60 ft", "30 × 50 ft", "20 × 30 ft"], "default": "30 × 40 ft"},
            {"id": "bedrooms", "label": "Bedrooms", "options": ["2", "3", "4"], "default": "3"},
            {"id": "floors", "label": "Storeys", "options": ["Single storey", "Two storeys"], "default": "Single storey"},
        ],
        "selects": [
            {"id": "facing", "label": "Facing", "options": ["North", "East", "South", "West"]},
            {"id": "footprint", "label": "Footprint", "options": ["Rectangle", "L-shape"]},
        ],
        "modal": None,
        "example_images": [
            ("img/real-photos/2d-floor-plan-two-bedroom-house.jpg", "Two-bedroom plan with labelled spaces", "Two-bedroom plan"),
            ("img/real-photos/3d-floor-plan-dark-background-blueprint.jpg", "3D floor plan on a dark blueprint background", "Blueprint floor plan"),
            # Free-to-use dimensioned plans (Wikimedia Commons; CC BY-SA
            # authors credited in the alt text, CC0 needs no attribution).
            ("img/tools/floor-plan-2bhk-bungalow.jpg", "2 BHK bungalow floor plan (Wikimedia Commons, CC BY-SA 4.0, Jithurad4539)", "2 BHK bungalow plan"),
            ("img/tools/floor-plan-3bedroom-coloured.jpg", "Coloured 3-bedroom home plan (Wikimedia Commons, CC BY-SA 4.0, S2dgent)", "3-bedroom coloured plan"),
            ("img/tools/floor-plan-cad-35x30-plot.jpg", "CAD home plan for a 35 by 30 ft plot (Wikimedia Commons, CC0, Er. Ayush Tomar)", "35x30 plot CAD plan"),
            ("img/tools/floor-plan-duplex-1395-sqft.jpg", "Duplex floor plan, 1,395 sq ft (Wikimedia Commons, CC BY-SA 4.0, SmartVilla)", "Duplex 1,395 sq ft plan"),
        ],
        "prompt_template": (
            "Generate a floor plan for a {plot_size} plot with {bedrooms} bedrooms "
            "on {floors}, facing {facing}, {footprint} footprint."
        ),
        "photo_preset": None,
        # No true before/after plan pair exists in the tree: slider None.
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the floor plan generator does",
            "eyebrow": "FLOOR PLAN GENERATOR",
            "headline": "Concept <span class=\"cap-red\">layouts</span> from a brief",
            "items": [
                ("Concept layouts from a brief", "Enter frontage and depth, set bedrooms and storeys, then generate a layout for that footprint."),
                ("Compare two arrangements", "Generate a second layout with the same plot and compare entrances, room access and circulation before choosing."),
                ("Plan, 3D model and elevation", "Open the same concept as a rotatable 3D model and check its exterior views from the house design page."),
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
            "title": "Why start with a generated plan",
            "items": [
                ("Free, no account", "Generate concept layouts without signing up or paying."),
                ("Measured, not sketched blind", "The brief starts from your plot dimensions, so rooms are sized against something real."),
                ("Circulation first", "Compare the route from the entrance to the kitchen and bedrooms before refining finishes."),
                ("Two options, one footprint", "Seeing two layouts for the same plot makes the trade-off visible instead of guessed."),
                ("A brief you can share", "Save the plan and its design ID and show the same concept to a designer or contractor."),
                ("Honest limits", "Generated layouts are planning concepts. Setbacks, structure and services need a professional check."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Enter the brief", "Set the frontage and depth, the bedroom count, storeys and facing direction."),
                ("Generate and compare", "Open the floor plan generator, generate a layout, then try a second arrangement on the same footprint."),
                ("Inspect in 3D", "Open the concept model and exterior views, record the design ID, and compare it with a revised brief."),
            ],
        },
        "explore": {
            "title": "Explore more floor plan tools",
            "cards": [
                ("Floor Plan Editor", "Draw walls and furniture at a measured scale and reopen a saved drawing.", "img/collections/30x40-house-design.webp", "/features/floor-plan-editor"),
                ("2D Floor Plan to 3D", "Trace measured walls in the Plan Studio and inspect the same layout as a 3D preview.", "img/collections/30x50-house-design.webp", "/features/floor-plan-to-3d"),
                ("AI House Design", "Start with a plot and brief, then inspect a dimensioned plan, 3D model and elevation.", "img/collections/bungalow-design.webp", "/features/ai-house-design"),
            ],
        },
        "faq": [
            ("Is the floor plan generator free?", "Yes. Generating concept layouts is free and needs no account."),
            ("Can I use a generated plan to build?", "No. It is a planning concept for early design. Have dimensions, structure and local requirements verified by a qualified professional before construction."),
            ("What plot sizes can I enter?", "The studio accepts widths from 15 to 150 ft and depths from 20 to 200 ft, with 1 to 6 bedrooms and 1 to 3 floors."),
            ("How do I compare two layouts?", "Generate a layout, note its design ID, then change one thing — the bedroom count, the facing or the footprint — and generate again on the same plot."),
            ("Does it show a 3D view?", "Yes. Open the same concept from the AI House Design page to inspect a rotatable 3D model and its exterior views."),
            ("What should I check before sharing a plan?", "Check entrances and room access, door swings against furniture, and that the stair — if any — lands where the upper floor can use it."),
        ],
        "cta": {
            "title": "Try the floor plan generator",
            "body": "Enter your plot and room count and compare two concept layouts for the same footprint.",
            "button": "Open the floor plan generator",
        },
        # The real working studio tool, not this guide page.
        "studio_link": "/floor-plan-generator",
    },

    "/features/floor-plan-creator": {
        "hero_title": "Floor Plan Creator",
        "hero_lead": (
            "Turn a brief into a first floor plan: plot dimensions, rooms and "
            "floors in, a dimensioned concept out. Free, no login, no signup."
        ),
        "hero_image": "img/real-photos/3d-floor-plan-top-view-three-bedroom-house.jpg",
        "hero_alt": "Top-down 3D floor plan of a three-bedroom house",
        "hero_section_image": "img/collections/3d-house-design.webp",
        "hero_section_alt": "3D house design",
        "badges": ["Free", "No login", "Brief to plan"],
        "panel_title": "Create your first floor plan",
        "tabs": None,
        "upload": {
            "label": "Upload a site sketch or plot photo (optional)",
            "hint": "A measured sketch or a photo of the plot helps you keep the brief honest. You can create a plan from dimensions alone.",
        },
        "groups": [
            {"id": "plot_size", "label": "Plot size", "options": ["30 × 40 ft", "40 × 60 ft", "30 × 50 ft", "20 × 30 ft"], "default": "30 × 40 ft"},
            {"id": "bedrooms", "label": "Bedrooms", "options": ["2", "3", "4"], "default": "3"},
            {"id": "floors", "label": "Storeys", "options": ["Single storey", "Two storeys"], "default": "Single storey"},
        ],
        "selects": [
            {"id": "facing", "label": "Facing", "options": ["North", "East", "South", "West"]},
            {"id": "footprint", "label": "Footprint", "options": ["Rectangle", "L-shape"]},
        ],
        "modal": None,
        "example_images": [
            ("img/real-photos/small-top-down-apartment-plan.jpg", "Small top-down apartment plan", "Small apartment plan"),
            ("img/real-photos/top-down-three-bedroom-apartment-plan.jpg", "Top-down plan of a three-bedroom apartment", "Three-bedroom apartment plan"),
            # Free-to-use dimensioned plans (Wikimedia Commons; CC BY-SA
            # authors credited in the alt text, CC0 needs no attribution).
            ("img/real-photos/3d-isometric-apartment-floor-plan.jpg", "3D isometric apartment floor plan", "Isometric apartment plan"),
            ("img/real-photos/top-down-3d-house-plan-bedrooms-garden.jpg", "Top-down 3D house plan with bedrooms and garden", "House plan with garden"),
            ("img/real-photos/top-down-apartment-plan-dining-living.jpg", "Top-down apartment plan with dining and living areas", "Dining and living plan"),
            ("img/real-photos/labelled-single-storey-dollhouse-house.jpg", "Labelled single-storey dollhouse house plan", "Single-storey dollhouse plan"),
        ],
        "prompt_template": (
            "Create a floor plan concept for a {plot_size} plot with {bedrooms} "
            "bedrooms on {floors}, facing {facing}, {footprint} footprint."
        ),
        "photo_preset": None,
        # A creator has no before/after: slider None.
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the floor plan creator does",
            "eyebrow": "FLOOR PLAN CREATOR",
            "headline": "Draw and refine in Plan <span class=\"cap-red\">Studio</span>",
            "items": [
                ("Brief to concept", "Plot dimensions, room list and facing direction become a first dimensioned layout."),
                ("Rooms and floors", "Set bedrooms and storeys, then see how the stair and circulation connect the levels."),
                ("Draw and refine in Plan Studio", "Open the concept in Plan Studio to move walls, place doors and check clearances at a measured scale."),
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
            "title": "Why create the plan this way",
            "items": [
                ("Free, no account", "Create concept plans without signing up or paying."),
                ("Start from measurements", "The plan is built on your plot size, so the rooms relate to a real site."),
                ("One brief, comparable options", "Change one input at a time and see what actually changes in the layout."),
                ("Stairs and access checked early", "A two-storey brief shows where the stair lands before rooms are fixed around it."),
                ("Editable, not frozen", "The concept opens in Plan Studio, where walls and furniture stay editable."),
                ("Honest limits", "The result is an early concept. Structure, services and local rules need a professional review."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Write the brief", "Record plot width and depth, entrance direction, bedroom count and storeys."),
                ("Generate the concept", "Create the plan and read it flat first: room sizes, door swings and the route from the entrance."),
                ("Refine in Plan Studio", "Open Plan Studio to trace, move and measure the layout, then inspect it in 3D."),
            ],
        },
        "explore": {
            "title": "Explore more floor plan tools",
            "cards": [
                ("AI Floor Plan Generator", "Compare concept layouts using plot dimensions, room count, storeys and facing.", "img/collections/contemporary-house-design.webp", "/floor-plan-generator"),
                ("Floor Plan Editor", "Draw walls and furniture at a measured scale and reopen a saved drawing.", "img/collections/duplex-house-design.webp", "/features/floor-plan-editor"),
                ("Sketch to Floor Plan", "Convert a measured sketch into editable lines using a trace of the original plan.", "img/collections/farmhouse-design.webp", "/features/sketch-to-floor-plan"),
            ],
        },
        "faq": [
            ("Is the floor plan creator free?", "Yes. Creating concept plans is free and needs no account."),
            ("What do I need before I start?", "Plot width and depth, the entrance direction, and how many bedrooms and floors you want. One measured wall is enough to scale a sketch."),
            ("Can I edit the plan after it is created?", "Yes. Open it in Plan Studio to move walls, add doors and furniture, and check clearances at a measured scale."),
            ("What is the difference from the AI floor plan generator?", "The creator turns your brief into a first plan; the generator compares several concept layouts for the same footprint. Both are free and both open in Plan Studio."),
            ("Can I use the plan to build?", "No. It is an early concept. Have dimensions, structure and local requirements verified by a qualified professional before construction."),
            ("Does it work for a two-storey house?", "Yes. Set two storeys in the brief and check where the stair lands and whether the upper landing gives private access to the bedrooms."),
        ],
        "cta": {
            "title": "Create your floor plan",
            "body": "Write the brief, generate the concept, then refine it in Plan Studio.",
            "button": "Open Plan Studio",
        },
        "studio_link": "/design-studio/#planStudio",
    },

    "/features/floor-plan-editor": {
        "hero_title": "Floor Plan Editor",
        "hero_lead": (
            "Draw walls and furniture at a measured scale, reopen a saved "
            "drawing, and export a plan. Free, no login, no signup."
        ),
        "hero_image": "img/feature-2d.webp",
        "hero_alt": "Architectural floor plan with dimensions and room labels",
        "hero_section_image": "img/collections/house-design-plan.webp",
        "hero_section_alt": "House design plan",
        "badges": ["Free", "No login", "Measured scale"],
        "panel_title": "Edit your floor plan",
        "tabs": None,
        "upload": {
            "label": "Upload a plan image to trace (optional)",
            "hint": "Add a floor-plan image as a reference, set the drawing width from a measured wall, then trace the straight walls.",
        },
        "groups": [
            {"id": "edit_task", "label": "What to edit", "options": ["Move a wall", "Resize a room", "Add furniture", "Repaint a surface"], "default": "Move a wall"},
        ],
        "selects": [
            {"id": "units", "label": "Units", "options": ["Metres", "Feet"]},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": "Edit the plan: {edit_task}. Work in {units} and keep the measured scale.",
        "photo_preset": None,
        # No true before/after pair exists: slider None.
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the floor plan editor does",
            "eyebrow": "FLOOR PLAN EDITOR",
            "headline": "Draw at a measured <span class=\"cap-red\">scale</span>",
            "items": [
                ("Draw at a measured scale", "Set the canvas width to a known measurement, then trace the outline and major partitions."),
                ("Move and repaint by command", "Use plain-language commands in Plan Studio, such as moving a wall or painting a selected object."),
                ("Save, reopen and export", "Save the project file to reopen it later, and export the plan for review."),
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
            "title": "Why edit in Plan Studio",
            "items": [
                ("Free, no account", "Draw and edit plans without signing up or paying."),
                ("Scale you can trust", "One known measurement sets the scale for the whole drawing."),
                ("Undo is safe", "Commands can be undone, so trying a move costs nothing."),
                ("Doors and clearances checked", "Place doors by hinge and closed position, then run the layout check for swings and overlaps."),
                ("Shared review links", "Share a viewer link for feedback and keep the editor link for collaborators."),
                ("Honest limits", "Confirm scale after importing an export into another application."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Set the scale", "Set the canvas width from a known measurement, then choose walls and trace the layout."),
                ("Edit the drawing", "Move walls, place doors and furniture, or use a plain-language command for a selected item."),
                ("Check and save", "Run the layout check, save the project file, and export the plan for review."),
            ],
        },
        "explore": {
            "title": "Explore more floor plan tools",
            "cards": [
                ("AI Floor Plan Generator", "Compare concept layouts using plot dimensions, room count, storeys and facing.", "img/collections/low-cost-village-house-design.webp", "/floor-plan-generator"),
                ("Layout Review & Clearance Checks", "Check measured door swings, furniture overlaps and object clearance in the drawing.", "img/collections/mansion-design.webp", "/features/layout-self-audit"),
                ("Image to CAD", "Trace a reference image and export measured drawing lines to DXF or DWG.", "img/collections/minimalist-house-design.webp", "/features/image-to-cad"),
            ],
        },
        "faq": [
            ("Is the floor plan editor free?", "Yes. Drawing and editing plans in Plan Studio is free and needs no account."),
            ("How do I set the scale?", "Measure one wall on site, enter that length as the canvas width, and trace the plan against it."),
            ("Can I reopen a saved plan?", "Yes. Save the project file and open it again later for revisions."),
            ("What can plain-language commands do?", "Move a wall or repaint a selected object, for example moving wall #1 right 60 cm. Undo restores the previous drawing."),
            ("Can I share the drawing?", "Yes. Share a viewer link for review and a separate editor link only with collaborators who should save revisions."),
            ("Can I export the plan?", "Yes. Export the drawing and check a known dimension after opening the export in another application."),
        ],
        "cta": {
            "title": "Edit your floor plan",
            "body": "Set the scale, trace the walls, and check doors and clearances before you share the plan.",
            "button": "Open Plan Studio",
        },
        "studio_link": "/design-studio/#planStudio",
    },

    "/features/sketch-to-floor-plan": {
        "hero_title": "Sketch to Floor Plan",
        "hero_lead": (
            "Convert a measured sketch into editable lines using a trace of the "
            "original plan. Free, no login, no signup."
        ),
        "hero_image": "img/real-photos/before-after-living-room-sketch-furnished.jpg",
        "hero_alt": "Living room sketch alongside a furnished design concept",
        "hero_section_image": "img/tools/floor-plan-3bedroom-coloured.jpg",
        "hero_section_alt": "Coloured three-bedroom floor plan",
        "badges": ["Free", "No login", "Sketch to lines"],
        "panel_title": "Turn your sketch into a plan",
        "tabs": None,
        "upload": {
            "label": "Upload your sketch",
            "hint": "Photograph the sketch straight-on. Mark one measured wall on it and label windows, stairs and fixed plumbing before tracing.",
        },
        "groups": [
            {"id": "sketch_type", "label": "Sketch type", "options": ["Hand-drawn sketch", "Printed plan", "CAD print"], "default": "Hand-drawn sketch"},
        ],
        "selects": [
            {"id": "scale_source", "label": "Scale from", "options": ["Measured wall", "Known room size"]},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": "Trace this {sketch_type} into an editable floor plan at the scale of the {scale_source}.",
        "photo_preset": None,
        # No true before/after pair exists (the hero is a single composite
        # image, not a separable pair): slider None.
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What sketch to floor plan does",
            "eyebrow": "SKETCH TO FLOOR PLAN",
            "headline": "Trace a measured <span class=\"cap-red\">sketch</span>",
            "items": [
                ("Trace a measured sketch", "Mark a measured wall, photograph the sketch straight-on and trace it in the studio."),
                ("Line detection on clean ink", "The line detection tool follows clean horizontal and vertical ink lines."),
                ("Editable lines out", "The trace becomes editable lines you can move, measure and inspect in 3D."),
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
            "title": "Why trace instead of redraw",
            "items": [
                ("Free, no account", "Trace sketches without signing up or paying."),
                ("Your sketch stays the reference", "The original stays beside the trace, so geometry can be checked against it."),
                ("Scale from one measurement", "A single measured wall sets the scale for the whole drawing."),
                ("Clean lines work best", "Straight, dark ink lines trace reliably; the result is still worth a manual review."),
                ("From sketch to 3D", "The traced lines open as a layout you can inspect in 3D."),
                ("Honest limits", "Automatic line detection works best on clear straight ink lines. Review the trace manually and close gaps between adjacent walls."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Measure and photograph", "Mark a measured wall on the sketch and photograph it straight-on."),
                ("Set the scale and trace", "Enter the drawing width from the measured wall and trace the straight walls."),
                ("Check units and gaps", "Check the units, close gaps between adjacent walls, and inspect the layout in 3D."),
            ],
        },
        "explore": {
            "title": "Explore more floor plan tools",
            "cards": [
                ("Floor Plan Editor", "Draw walls and furniture at a measured scale and reopen a saved drawing.", "img/collections/modern-house-design.webp", "/features/floor-plan-editor"),
                ("Image to CAD", "Trace a reference image and export measured drawing lines to DXF or DWG.", "img/collections/north-facing-house-design.webp", "/features/image-to-cad"),
                ("AI Floor Plan Generator", "Compare concept layouts using plot dimensions, room count, storeys and facing.", "img/collections/passive-house-design.webp", "/floor-plan-generator"),
            ],
        },
        "faq": [
            ("Is sketch to floor plan free?", "Yes. Tracing a sketch in Plan Studio is free and needs no account."),
            ("What makes a sketch trace well?", "Clean, straight, dark ink lines on a light background, photographed straight-on without perspective distortion."),
            ("How do I set the scale?", "Measure one wall on the sketch, enter that length as the drawing width, and the trace follows that scale."),
            ("Does it read doors and windows automatically?", "No. Line detection follows straight walls best. Mark doors, windows and stairs yourself and review the trace manually."),
            ("Can I use a PDF scan?", "Use a clear image of the plan. Dense or low-contrast scans trace poorly — a clean photo of the drawing works better."),
            ("What do I get after tracing?", "Editable lines at a measured scale, which you can refine in Plan Studio and inspect in 3D."),
        ],
        "cta": {
            "title": "Turn your sketch into a plan",
            "body": "Measure one wall, photograph the sketch straight-on, and trace it into editable lines.",
            "button": "Open Plan Studio",
        },
        "studio_link": "/design-studio/#planStudio",
    },

    "/features/image-to-cad": {
        "hero_title": "Image to CAD",
        "hero_lead": (
            "Trace a reference image and export measured drawing lines to DXF "
            "or DWG from the Plan Studio. Free, no login, no signup."
        ),
        "hero_image": "img/real-photos/2d-floor-plan-house-garage-garden.jpg",
        "hero_alt": "Measured floor plan showing house, garage and garden",
        "hero_section_image": "img/tools/floor-plan-cad-35x30-plot.jpg",
        "hero_section_alt": "CAD floor plan for a 35 by 30 plot",
        "badges": ["Free", "No login", "DXF / DWG export"],
        "panel_title": "Convert a plan image to CAD",
        "tabs": None,
        "upload": {
            "label": "Upload your plan image or PDF",
            "hint": "Use a clear, high-contrast drawing with dark lines on a light background. JPEG, PNG, WebP, BMP or a readable PDF, under 8 MB.",
        },
        "groups": [
            {"id": "profile", "label": "Trace profile", "options": ["General drawing", "Architectural plan"], "default": "Architectural plan"},
        ],
        "selects": [
            {"id": "export", "label": "Export format", "options": ["DXF", "DWG"]},
        ],
        "modal": None,
        "example_images": [
            ("img/real-photos/2d-floor-plan-house-garage-garden.jpg", "Measured floor plan showing house, garage and garden", "House, garage and garden plan"),
        ],
        "prompt_template": "Trace the straight lines from this plan image and export as {export}.",
        "photo_preset": None,
        # No true before/after pair exists: slider None.
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What image to CAD does",
            "eyebrow": "IMAGE TO CAD",
            "headline": "Trace straight <span class=\"cap-red\">lines</span> at scale",
            "items": [
                ("Trace straight lines at scale", "Set the scale from a measured wall and trace horizontal and vertical lines from a clear drawing."),
                ("DXF or DWG export", "Export the traced lines from Plan Studio and open them in your CAD viewer."),
                ("PDF first pages", "A readable PDF first page can be traced the same way as an image."),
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
            "title": "Why trace to CAD",
            "items": [
                ("Free, no account", "Trace and export without signing up or paying."),
                ("Measured, not guessed", "One known dimension sets the scale, so the export carries real measurements."),
                ("Clean drawings trace best", "Dark lines on a light background give the most reliable trace."),
                ("Check before sharing", "Open the export in your CAD viewer and verify a known dimension before sending it on."),
                ("Your drawing stays editable", "Traced lines can be refined in Plan Studio before export."),
                ("Honest limits", "The export contains traced lines only. Drawing sets, material specifications and engineering details require additional work."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload and set the scale", "Choose a clear plan image and enter its real width in metres from a measured wall."),
                ("Trace the lines", "Trace the structural lines, using the architectural profile for clean plan drawings."),
                ("Export and verify", "Export DXF or DWG, open it in your CAD viewer, and check a known measurement again."),
            ],
        },
        "explore": {
            "title": "Explore more floor plan tools",
            "cards": [
                ("Image to DXF / DWG", "Trace horizontal and vertical lines from a clear drawing at a scale you set.", "img/collections/single-floor-house-design.webp", "/image-to-dxf"),
                ("Floor Plan Editor", "Draw walls and furniture at a measured scale and reopen a saved drawing.", "img/collections/small-house-design.webp", "/features/floor-plan-editor"),
                ("Sketch to Floor Plan", "Convert a measured sketch into editable lines using a trace of the original plan.", "img/collections/south-facing-house-design.webp", "/features/sketch-to-floor-plan"),
            ],
        },
        "faq": [
            ("Is image to CAD free?", "Yes. Tracing and DXF export are free and need no account."),
            ("What files can I upload?", "JPEG, PNG, WebP or BMP under 8 MB and 16 megapixels, or a readable PDF. The first page is used."),
            ("How do I set the scale?", "Measure one wall in the drawing and enter its real width in metres. All traced lines follow that scale."),
            ("What is the difference from the Image to DXF tool?", "They are the same workflow: this page is the guide, and /image-to-dxf is the studio tool that runs the trace."),
            ("What does the export contain?", "Traced straight lines on one layer, in DXF format. It does not include materials, dimensions text or engineering details."),
            ("The trace found no lines. What now?", "Use a cleaner, higher-contrast drawing with dark lines on a light background, or trace the walls manually in Plan Studio."),
        ],
        "cta": {
            "title": "Convert your plan image to CAD",
            "body": "Upload a clear drawing, set the scale from a measured wall, and export DXF or DWG.",
            "button": "Open the Image to DXF tool",
        },
        "studio_link": "/image-to-dxf",
    },

    "/features/ai-house-design": {
        "hero_title": "AI House Design",
        "hero_lead": (
            "Start with a plot and brief, then inspect a dimensioned floor plan, "
            "rotatable 3D model and elevation from the generated concept. Free, "
            "no login, no signup."
        ),
        "hero_image": "img/real-photos/aerial-3d-floor-plan-modern-house-garden.jpg",
        "hero_alt": "Aerial 3D floor plan of a modern house with a garden",
        "hero_section_image": "img/tools/hero-modern-house-golden-hour.jpg",
        "hero_section_alt": "Modern house at golden hour",
        "badges": ["Free", "No login", "Plan + 3D + elevation"],
        "panel_title": "Design your house from a brief",
        "tabs": None,
        "upload": {
            "label": "Upload a reference photo or sketch (optional)",
            "hint": "A plot photo or a sketch of a house you like helps you compare the concept. The brief works from dimensions alone.",
        },
        "groups": [
            {"id": "plot_size", "label": "Plot size", "options": ["30 × 40 ft", "40 × 60 ft", "30 × 50 ft", "20 × 30 ft"], "default": "30 × 40 ft"},
            {"id": "bedrooms", "label": "Bedrooms", "options": ["2", "3", "4"], "default": "3"},
            {"id": "floors", "label": "Storeys", "options": ["Single storey", "Two storeys"], "default": "Single storey"},
        ],
        "selects": [
            {"id": "facing", "label": "Facing", "options": ["North", "East", "South", "West"]},
            {"id": "style", "label": "Style", "options": ["Modern", "Traditional", "Minimalist"]},
        ],
        "modal": None,
        "example_images": [
            ("img/real-photos/white-minimalist-apartment-3d-plan.jpg", "White minimalist apartment 3D plan", "Minimalist apartment plan"),
            ("img/real-photos/two-storey-isometric-house-labelled-floors.jpg", "Two-storey isometric house with labelled floors", "Two-storey labelled house"),
        ],
        "prompt_template": (
            "Design a {style} house on a {plot_size} plot with {bedrooms} bedrooms "
            "on {floors}, facing {facing}."
        ),
        "photo_preset": None,
        # The split-view file exists (real-photos/2d-floor-plan-3d-interior-
        # split-view.jpg) but it is ONE composite image — plan above a 3D
        # interior — not a separable before/after pair of the same scene.
        # Using two different plan/3D files as a slider would show two
        # different houses, which the same-scene rule forbids. Slider None;
        # the composite is the hero instead.
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What AI house design does",
            "eyebrow": "AI HOUSE DESIGN",
            "headline": "Brief to <span class=\"cap-red\">plan</span>, model and elevation",
            "items": [
                ("Brief to plan, model and elevation", "Plot, facing and room count become a labelled plan, a rotatable 3D model and exterior views."),
                ("Compare revised briefs", "Change the brief and compare the new concept against the earlier design ID."),
                ("A concept you can build on", "Open the plan in the builder and studio to refine layout, finishes and furniture."),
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
            "title": "Why start with a generated concept",
            "items": [
                ("Free, no account", "Generate house concepts without signing up or paying."),
                ("Plan, model and elevation together", "One concept gives you the flat plan, the massing and the outside view."),
                ("Facing and plot first", "The brief starts from the site, so orientation and access shape the plan."),
                ("Revisions stay comparable", "Each concept keeps a design ID, so a revised brief can be compared with the original."),
                ("From concept to builder", "Open the same concept in the 3D builder to test roofs, finishes and furniture."),
                ("Honest limits", "The plan and geometry are for early design. Photoreal photo-studio results are separate visual interpretations, and a professional must verify dimensions and regulations."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Enter the brief", "Set plot dimensions, facing and room count."),
                ("Inspect plan, model and elevation", "Read the labelled plan, rotate the model, and check the exterior views."),
                ("Revise and record", "Record the design ID, revise the brief, and compare the new concept with the earlier one."),
            ],
        },
        "explore": {
            "title": "Explore more house design tools",
            "cards": [
                ("3D Model Generator", "Generate a house massing model from a floor plan and export it as GLB.", "img/feature-4d.webp", "/ai-3d-model-generator"),
                ("AI Floor Plan Generator", "Compare concept layouts using plot dimensions, room count, storeys and facing.", "img/collections/traditional-house-design.webp", "/floor-plan-generator"),
                ("2D Floor Plan to 3D", "Trace measured walls in the Plan Studio and inspect the same layout as a 3D preview.", "img/collections/villa-design.webp", "/features/floor-plan-to-3d"),
            ],
        },
        "faq": [
            ("Is AI house design free?", "Yes. Generating house concepts is free and needs no account."),
            ("What does one concept include?", "A dimensioned floor plan with labelled rooms, a rotatable 3D model, and exterior elevation views."),
            ("Can I use the concept to build?", "No. It is an early design concept. A qualified professional should verify dimensions, regulations and building requirements."),
            ("How do I compare two concepts?", "Record the design ID of the first concept, change the brief, and generate again. Compare room access, daylight and the stair before choosing finishes."),
            ("What plot sizes work?", "The designer works from the plot dimensions in your brief, including common plots such as 30 × 40 ft and 40 × 60 ft."),
            ("Can I change the concept afterwards?", "Yes. Open it in the 3D builder to test roofs, finishes and furniture, or in Plan Studio to edit the measured layout."),
        ],
        "cta": {
            "title": "Design your house",
            "body": "Enter your plot and brief, then inspect the plan, model and elevation of the concept.",
            "button": "Open the 3D model generator",
        },
        "studio_link": "/ai-3d-model-generator",
    },
}

# New pages this section creates (parent merges into PAGES). The
# floor-plan-generator entry is an ACTION-ONLY correction of an existing
# page: title/summary/sections copied verbatim from FEATURE_ROWS, only the
# action changes from ("Open the workflow", "/designer") to the real tool.
# If the parent merge is new-pages-only, apply just the action.
PAGE_ADDITIONS = {
    "/features/floor-plan-creator": {
        "title": "Floor Plan Creator",
        "summary": (
            "Turn a brief into a first floor plan: plot dimensions, rooms and "
            "floors in, a dimensioned concept out. Refine it in Plan Studio."
        ),
        "sections": (
            ("How it works", "Write the brief with plot width and depth, entrance direction, bedroom count and storeys. Generate the concept, read the plan flat first, then open it in Plan Studio to trace, move and measure the layout."),
            ("What to verify", "Generated plans are planning concepts. Confirm actual setbacks, structure and services with a professional, and check the stair landing and door swings before treating the layout as final."),
        ),
        "action": ("Open Plan Studio", "/design-studio/#planStudio"),
        "image": "real-photos/2d-floor-plan-3d-interior-split-view.jpg",
        "alt": "Floor plan above a furnished three-dimensional interior view",
        "related": ("/features/floor-plan-generator", "/features/floor-plan-editor", "/solutions/self-builders"),
        "kind": "feature",
    },
    "/features/floor-plan-generator": {
        "title": "AI Floor Plan Generator",
        "summary": "Compare concept layouts using plot dimensions, room count, storeys and facing direction.",
        "sections": (
            ("How it works", "Enter the frontage and depth, set bedrooms and storeys, then generate a layout. Compare entrances and room access before trying a second arrangement."),
            ("What to verify", "Generated layouts are planning concepts. Confirm actual setbacks, structure and services with a professional."),
        ),
        "action": ("Open the floor plan generator", "/floor-plan-generator"),
        "image": "feature-2d.webp",
        "alt": "Architectural floor plan with dimensions and room labels",
        "related": ("/features/floor-plan-generator", "/features/room-planner", "/solutions/homeowners"),
        "kind": "feature",
    },
}

# 301 aliases. The three floor-plan aliases fix the dead links found on
# /resources/floor-plan-examples (see report: the two /features/tools/ hrefs
# do not occur anywhere in the rebuild tree, but the aliases catch them if
# they exist in the live deployment or in a cached page). The fourth alias
# fixes the /solutions/real-estate 404 from the Dec 24 URL audit, which no
# footer or menu link points at — included here because no other builder
# owns Solutions and the rebuild goal is zero 404s.
ALIASES_ADD = {
    "/features/tools/floor-plan-generator": "/floor-plan-generator",
    "/features/tools/house-plan-generator": "/features/ai-house-design",
    "/features/tools/image-to-dxf-dwg": "/image-to-dxf",
    "/solutions/real-estate": "/solutions/real-estate-agents",
}

# No new before/after pairs: the only true pairs in static/img/features/
# (interior-design, exterior-design, image-enhancement) already have
# COMPARISON_IMAGES entries, and no floor-plan pair exists.
COMPARISON_ADD = {}

# LEGACY_FEATURE_LABELS corrections (parent applies in site_sections.py).
# Both header menu and footer resolve through feature_destination(), which
# already checks STUDIO_DESTINATIONS first — so "AI floor plan generator"
# already lands on /floor-plan-generator today. These fixes make the
# LEGACY map itself correct, so any direct LEGACY use points at the real
# page instead of a guide page.
MENU_FIXES = [
    ("AI floor plan generator", "/floor-plan-generator"),
    ("Floor plan creator", "/features/floor-plan-creator"),
]

# Real dimensioned plan images for the creator/generator example panels.
# Downloaded by the parent (2026-12-24) into static/img/tools/ and wired
# into example_images above. Sources (Wikimedia Commons):
# floor-plan-2bhk-bungalow.jpg — CC BY-SA 4.0, Jithurad4539
# floor-plan-3bedroom-coloured.jpg — CC BY-SA 4.0, S2dgent
# floor-plan-cad-35x30-plot.jpg — CC0, Er. Ayush Tomar
# floor-plan-duplex-1395-sqft.jpg — CC BY-SA 4.0, SmartVilla
# CC BY-SA authors are credited in the example alt text on the page.
IMAGES_NEEDED = []
