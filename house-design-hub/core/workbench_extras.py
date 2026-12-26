"""Competitor extras (home-design.ai tools we did not have) — rebuild 2026-12-24.

Pure data only: no imports, no side effects. Parent merges these dicts
into core/site_sections.py.

Placement rule applied throughout: prefer aliasing to a real equivalent
page over creating a thin new page. A new page exists only where the site
has no equivalent at all (fence, pool, driveway, lighting plan, home
organization, dining room). No new solution role was invented: the
site's eleven roles already cover every competitor section, so the one
solution placement is a related-link addition, not a new role. Nothing
goes to the footer except links that already exist there. No
testimonials, prices, reviews or stats are invented anywhere.
"""

# No new workbench (panel) pages: the six new pages below are plain
# guides, and every other extra maps to an existing page that already has
# (or will get, from its own section builder) its workbench.
WORKBENCH = {}

PAGE_ADDITIONS = {
    "/features/tools/fence-design": {
        "title": "AI Fence Design",
        "summary": (
            "Plan a fence for the plot boundary: height, materials, gate "
            "position and sightlines, checked against the house and the street."
        ),
        "sections": (
            ("How it works", "Measure the boundary and mark the gate, driveway and any existing trees. Compare a low front fence that keeps the house visible with a taller side fence for privacy, and check both against the same street view."),
            ("What to verify", "Fence height, materials and placement can be restricted by local rules and neighbours. Confirm the boundary line and any planning requirements before ordering materials."),
        ),
        "action": ("Open the fence designer", "/features/tools/fence-design"),
        "image": "tools/user-fence-wood-plank.webp",
        "alt": "Plain vertical-plank timber fence with a grass strip below",
        "related": ("/features/exterior-design", "/features/garden-landscape-design", "/solutions/landscapers"),
        "kind": "feature",
    },
    "/features/tools/pool-design": {
        "title": "AI Pool Design",
        "summary": (
            "Place a pool beside the house with a terrace, shade and a clear "
            "route from the back door — and keep the safety and drainage "
            "questions visible from the start."
        ),
        "sections": (
            ("How it works", "Mark the house, the sunny hours and the route from the back door. Compare a pool parallel to the house with one set across the garden, and keep a separate dry route to the seating area."),
            ("What to verify", "Pools need fencing or a barrier, drainage, and a structure and services check. Confirm local safety rules and get a professional review before excavation."),
        ),
        "action": ("Open the pool designer", "/features/tools/pool-design"),
        "image": "tools/user-pool-dusk.webp",
        "alt": "Modern wood-and-white house at dusk with a rectangular pool, palms and tropical planting",
        "related": ("/features/exterior-design", "/features/garden-landscape-design", "/use/ai-backyard-design"),
        "kind": "feature",
    },
    "/features/tools/driveway-design": {
        "title": "AI Driveway Design",
        "summary": (
            "Plan a driveway that fits the vehicle, the turning space and the "
            "street entrance, with drainage and a clear walking route to the door."
        ),
        "sections": (
            ("How it works", "Measure the vehicle length and the turning area, then draw the driveway with the car parked and the doors open. Keep a separate walking route to the entrance that does not cross the turning space."),
            ("What to verify", "Check the street crossover, drainage fall and surface material against local rules. Confirm the gate swing and sightlines at the entrance before laying a surface."),
        ),
        "action": ("Open the driveway designer", "/features/tools/driveway-design"),
        "image": "tools/user-driveway-gravel-picket.webp",
        "alt": "Grey shingle house with a gravel circular driveway and a white picket fence",
        "related": ("/features/exterior-design", "/features/garden-landscape-design", "/solutions/homeowners"),
        "kind": "feature",
    },
    "/features/tools/lighting-plan-generator": {
        "title": "Lighting Plan Generator",
        "summary": (
            "Plan lighting on the floor plan: task lights where work happens, "
            "ambient light for the room, and controls reachable from the door "
            "and the bed."
        ),
        "sections": (
            ("How it works", "Start from the measured plan and mark where people read, cook, work and walk. Place task lights over those spots first, then add ambient lighting and check that switches sit by the door and within reach of the bed."),
            ("What to verify", "Light levels, glare and circuit loads need a professional check. Compare the plan in daylight and under evening lamps before fixing positions."),
        ),
        "action": ("Open Plan Studio", "/design-studio/#planStudio"),
        "image": "feature-2d.webp",
        "alt": "Architectural floor plan with dimensions and room labels",
        "related": ("/features/floor-plan-editor", "/features/interior-design", "/features/moodboard"),
        "kind": "feature",
    },
    "/features/tools/home-organization": {
        "title": "Home Organization",
        "summary": (
            "Organize storage around how the room is used: what is reached "
            "daily, what is stored away, and what can leave the room entirely."
        ),
        "sections": (
            ("How it works", "Photograph the room and list what lives in it. Separate daily-use items from stored items, place storage at a reachable height, and clear one surface at a time so the walking routes stay open."),
            ("What to verify", "Measure the deepest item and the drawer travel before buying storage. Confirm tall furniture can be securely fixed, and keep the door swing and walking routes clear."),
        ),
        "action": ("Open the room planner", "/features/room-planner"),
        "image": "real-photos/before-after-living-room-sketch-furnished.jpg",
        "alt": "Living room sketch alongside a furnished design concept",
        "related": ("/features/declutter-empty-room", "/features/room-planner", "/use/ai-closet-design"),
        "kind": "feature",
    },
    "/features/tools/dining-room-design": {
        "title": "Dining Room Design",
        "summary": (
            "Plan a dining room around the table: chairs pulled out, a clear "
            "route to the kitchen, and light over the table."
        ),
        "sections": (
            ("How it works", "Measure the table with every chair pulled out and draw the route from the kitchen to the table. Keep a slim storage unit on a wall that does not block the walkway, and hang the light over the centre of the table."),
            ("What to verify", "Check chair clearance against walls and door swings, and confirm the table and chairs fit through the hallway and doors on delivery."),
        ),
        "action": ("Open photo studio", "/design-studio/#photo-studio"),
        "image": "real-photos/isometric-3d-interior-kitchen-living-room.jpg",
        "alt": "Isometric kitchen and living room with a seating area",
        "related": ("/use/ai-living-room-design", "/use/ai-kitchen-design", "/features/interior-design"),
        "kind": "feature",
    },
}

# Every alias target was verified live in the rebuild tree (PAGES, a Flask
# route, a studio flagship, or a page created by this rebuild).
ALIASES_ADD = {
    # Outdoor
    "/features/tools/front-yard-design": "/features/garden-landscape-design",
    # NOTE: /features/tools/garden-design is NOT aliased: it is a real
    # rebuilt page (workbench_exterior.py). The competitor "Garden Design
    # AI" tool maps to that new page instead (see EXTRAS_MAP).
    # Image enhancement (footer/menu labels resolve here already; these
    # aliases cover the old direct URLs too)
    "/features/photo-enhancer": "/features/image-enhancement",
    "/features/tools/image-upscaling-guide": "/features/image-enhancement",
    # Furniture tools (the studio flagship /ai-furniture-generator and the
    # /features/furniture-finder-shopping page are the live equivalents)
    "/features/tools/ai-furniture-generator": "/features/furniture-finder-shopping",
    "/features/tools/furniture-try-on": "/features/furniture-finder-shopping",
    # Plan / 3D
    "/features/tools/floor-plan-to-elevation": "/features/floor-plan-to-3d",
    "/features/tools/floor-plan-rendering": "/features/floor-plan-to-3d",
    "/features/tools/image-to-3d": "/ai-3d-model-generator",
    "/features/tools/3d-showroom": "/gallery/3d-renders",
    "/features/tools/real-estate-3d-walkthrough": "/features/3d-video-walkthrough",
    "/features/tools/floor-plan-optimization": "/features/layout-self-audit",
    "/features/tools/floor-plan-furniture-layout": "/features/room-planner",
    # Colour / finish / decor
    "/features/paint-color-visualizer": "/features/material-color-swap",
    "/features/tools/wallpaper-design": "/features/material-color-swap",
    "/features/tools/color-palette": "/features/moodboard",
    # Room / home
    "/features/tools/furniture-eraser": "/features/declutter-empty-room",
    # 26 Dec 2026: /features/tools/room-cleaner is the legacy duplicate of
    # the same tool — a stub page auto-generated from PHOTO_TASKS
    # ("Room cleaner") with no workbench entry, while the canonical new
    # page is /features/declutter-empty-room. Redirect, do not rebuild.
    "/features/tools/room-cleaner": "/features/declutter-empty-room",
    # 26 Dec 2026, round 2 (dead links from the full-site sweep): the
    # guides hub was never built under /design-resources/ — the live hub
    # is /resources/guides. The room-photo-to-video guide never existed
    # either — the live tool is /image-to-video. Both 301.
    "/design-resources/guides": "/resources/guides",
    "/resources/guides/room-photo-to-video": "/image-to-video",
    "/features/tools/ai-renovation": "/features/interior-design",
    "/features/tools/barndominium": "/topic/farmhouse-design",
}

# No new before/after pairs: no extra needs one.
COMPARISON_ADD = {}

# No menu-label corrections needed: every label the extras touch already
# resolves through LEGACY_FEATURE_LABELS / STUDIO_DESTINATIONS
# ("Paint color visualizer" -> /features/material-color-swap,
# "Garden design" -> /features/garden-landscape-design).
MENU_FIXES = []

# No new images needed: every new guide page uses an image already in
# static/img/ (verified on disk).
IMAGES_NEEDED = []

# One related-link addition on an existing solution page. No new solution
# role: the site's eleven roles already cover the competitor sections.
# Parent applies this to the solution page's related links.
SOLUTIONS_ADD = {
    "real-estate-agents": {
        "related_add": ("/features/3d-video-walkthrough",),
        "note": (
            "Real Estate 3D Walkthrough: link the 3D walkthrough planning "
            "page from the Real Estate Agents solution page, so agents "
            "showing a vacant listing can plan a camera route for the "
            "presentation."
        ),
    },
}

# Homepage: only sections that are real and verifiable. No testimonials
# are invented — the Homeowner stories section stays empty until real
# stories exist.
HOMEPAGE_NOTES = [
    ("Design any room grid",
     "buildable",
     "Link the existing live room pages: /use/ai-kitchen-design, "
     "/use/ai-bathroom-design, /use/ai-bedroom-design, "
     "/use/ai-living-room-design, /use/ai-office-design, "
     "/use/ai-closet-design, /use/ai-backyard-design. No new content needed."),
    ("Outdoor design strip (roof / fence / pool / driveway / patio / yard)",
     "buildable",
     "Link the aliased and new pages: /resources/roof-elevation-guides, "
     "/features/tools/fence-design, /features/tools/pool-design, "
     "/features/tools/driveway-design, /features/tools/patio-design, "
     "/use/ai-backyard-design, /features/garden-landscape-design."),
    ("Stats strip",
     "buildable",
     "Use the published catalogue count only: 7,968 house designs "
     "(verified: len(catalog.DESIGNS) == 7968). No other numbers — do not "
     "invent counts for tools, users, rooms or projects."),
    ("Testimonials / customer stories",
     "cannot build honestly",
     "No customer stories exist on the site; the Homeowner stories section "
     "is empty for that reason. Do not invent testimonials, reviews or "
     "star ratings. Leave empty until real stories are supplied."),
]

# Complete coverage of the Dec 24 competitor crawl: 36 tools, none dropped.
# placement is one of: features-existing (page already live),
# features-alias (301 alias to a real equivalent), features-new-page
# (plain guide page in PAGE_ADDITIONS above), or
# features-alias + solutions (alias plus a SOLUTIONS_ADD related link).
EXTRAS_MAP = [
    ("AI Roof Design", "features-existing", "/features/tools/roof-design"),
    ("AI Fence Design", "features-new-page", "/features/tools/fence-design"),
    ("AI Pool Design", "features-new-page", "/features/tools/pool-design"),
    ("AI Driveway Design", "features-new-page", "/features/tools/driveway-design"),
    ("AI Patio Design", "features-existing", "/features/tools/patio-design"),
    ("AI Front Yard Design", "features-alias", "/features/garden-landscape-design"),
    ("AI Backyard Design", "features-existing", "/use/ai-backyard-design"),
    ("Garden Design AI", "features-new-page", "/features/tools/garden-design"),
    ("Floor Plan to Elevation", "features-alias", "/features/floor-plan-to-3d"),
    ("Lighting Plan Generator", "features-new-page", "/features/tools/lighting-plan-generator"),
    ("Paint Color Visualizer", "features-alias", "/features/material-color-swap"),
    ("Room Perspective Changer", "features-existing", "/features/tools/room-perspective"),
    ("AI Home Organization", "features-new-page", "/features/tools/home-organization"),
    ("AI Renovation", "features-alias", "/features/interior-design"),
    ("Furniture Eraser", "features-alias", "/features/declutter-empty-room"),
    ("AI Closet Design", "features-existing", "/use/ai-closet-design"),
    ("Bedroom Design AI", "features-existing", "/use/ai-bedroom-design"),
    ("Kitchen Design AI", "features-existing", "/use/ai-kitchen-design"),
    ("Bathroom Design AI", "features-existing", "/use/ai-bathroom-design"),
    ("Living Room Design AI", "features-existing", "/use/ai-living-room-design"),
    ("Dining Room Design AI", "features-new-page", "/features/tools/dining-room-design"),
    ("Home Office Design AI", "features-existing", "/use/ai-office-design"),
    ("Barndominium", "features-alias", "/topic/farmhouse-design (closest existing collection; no barndominium catalogue designs exist)"),
    ("3D Showroom", "features-alias", "/gallery/3d-renders"),
    ("Real Estate 3D Walkthrough", "features-alias + solutions", "/features/3d-video-walkthrough (alias); related link added on /solutions/real-estate-agents"),
    ("Image to 3D", "features-alias", "/ai-3d-model-generator"),
    ("Image to CAD", "features-existing", "/features/image-to-cad (guide) + /image-to-dxf (studio tool)"),
    ("AI Floor Plan Optimization", "features-alias", "/features/layout-self-audit"),
    ("AI Floor Plan Furniture Layout", "features-alias", "/features/room-planner"),
    ("Virtual Staging AI", "features-existing", "/features/virtual-staging"),
    ("Home Decor AI", "features-existing", "/features/tools/home-decor-ideas"),
    ("Wallpaper Design", "features-alias", "/features/material-color-swap"),
    ("AI Color Palette", "features-alias", "/features/moodboard"),
    ("Floor Plan Rendering", "features-alias", "/features/floor-plan-to-3d"),
    ("Sketch to Floor Plan", "features-existing", "/features/sketch-to-floor-plan"),
    ("Floor Plan Editor", "features-existing", "/features/floor-plan-editor"),
]
