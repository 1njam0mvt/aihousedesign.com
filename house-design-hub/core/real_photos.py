"""Real design photos supplied by the site owner (Dec 2026).

35 real photos (no copyright, per the owner) to use in the gallery instead of the
drawn plan thumbnails. The drawn thumbnails are kept as "concept previews" on the
/gallery page. Photos are examples of a style/room, not renders of one specific
parametric design -- see the FAQ answer "Do the designs show real photos?".

Files live in static/img/real-photos/ under the descriptive filenames below.
They are NOT uploaded by the GitHub MCP tools (those store text, not binary images);
drop the renamed files into static/img/real-photos/ with git/GitHub web upload.
Each entry: file, alt (unique), caption, room, kind, design_id (homepage featured
card the photo illustrates, or None).
"""

REAL_PHOTOS = [
    {"file": "aerial-3d-floor-plan-modern-house-garden.jpg", "original": "images.jpg", "alt": "Aerial 3D floor plan of a modern house with open living and dining areas, bedrooms and garden", "caption": "Aerial 3D floor plan — modern house with garden", "room": "exterior", "kind": "plan", "design_id": None},
    {"file": "modern-two-storey-house-wood-facade.jpg", "original": "images (1).jpg", "alt": "Modern two-storey house 3D model with wood facade, balcony and front entrance", "caption": "Modern two-storey house, wood facade", "room": "exterior", "kind": "exterior", "design_id": None},
    {"file": "isometric-3d-interior-kitchen-living-room.jpg", "original": "images (2).jpg", "alt": "Isometric 3D interior of a house showing kitchen, living room and dining area with autumn trees outside", "caption": "Open kitchen and living room, isometric 3D interior", "room": "kitchen", "kind": "interior", "design_id": None},
    {"file": "2d-floor-plan-two-bedroom-house.jpg", "original": "images (3).jpg", "alt": "Black and white 2D floor plan of a two-bedroom house with living room, dining room and kitchen", "caption": "2D floor plan — two-bedroom house", "room": "", "kind": "plan", "design_id": None},
    {"file": "2d-floor-plan-house-garage-garden.jpg", "original": "images (4).jpg", "alt": "2D floor plan of a house with garage, bedrooms, bathrooms and green garden", "caption": "2D floor plan — house with garage and garden", "room": "", "kind": "plan", "design_id": None},
    {"file": "dollhouse-cutaway-two-storey-house-garden.jpg", "original": "images (5).jpg", "alt": "Cutaway 3D view of a two-storey house showing bedrooms, living room and dining area in a garden", "caption": "Two-storey dollhouse cutaway in a garden", "room": "living", "kind": "render", "design_id": 1},
    {"file": "3d-floor-plan-top-view-three-bedroom-house.jpg", "original": "images (6).jpg", "alt": "Top-view 3D floor plan of a three-bedroom house with living room, kitchen and bathrooms", "caption": "3D floor plan, top view — three bedrooms", "room": "", "kind": "plan", "design_id": None},
    {"file": "luxury-villa-exterior-night.jpg", "original": "images (7).jpg", "alt": "Luxury two-storey villa exterior at night with warm lights, balconies and landscaped garden", "caption": "Luxury villa exterior at night", "room": "exterior", "kind": "exterior", "design_id": None},
    {"file": "3d-isometric-apartment-floor-plan.jpg", "original": "images (8).jpg", "alt": "Isometric 3D floor plan of an apartment with living room, kitchen, bedroom and bathroom", "caption": "3D isometric apartment floor plan", "room": "living", "kind": "plan", "design_id": 8},
    {"file": "modern-villa-swimming-pool-terrace-3d.jpg", "original": "images (9).jpg", "alt": "Modern villa 3D model with swimming pool, terrace, garden and open living spaces", "caption": "Modern villa with swimming pool and terrace", "room": "exterior", "kind": "render", "design_id": None},
    {"file": "modern-glass-two-storey-house-cutaway.jpg", "original": "images (10).jpg", "alt": "Modern glass two-storey house cutaway showing living room, dining room and bedrooms", "caption": "Modern glass two-storey house, cutaway", "room": "living", "kind": "render", "design_id": None},
    {"file": "modern-house-cross-section-night-living-kitchen.jpg", "original": "images (11).jpg", "alt": "Cross-section of a modern house at night showing living room and kitchen with blue accent lighting", "caption": "Modern house cross-section at night", "room": "living", "kind": "render", "design_id": None},
    {"file": "three-storey-house-cutaway-bedrooms.jpg", "original": "images (12).jpg", "alt": "Cutaway 3D view of a three-storey house with bedrooms, living rooms and staircase", "caption": "Three-storey house cutaway — bedrooms", "room": "bedroom", "kind": "render", "design_id": None},
    {"file": "apartment-building-cutaway-night.jpg", "original": "images (13).jpg", "alt": "Cutaway 3D view of a multi-storey apartment building at night with parking and lit interiors", "caption": "Apartment building cutaway at night", "room": "exterior", "kind": "render", "design_id": None},
    {"file": "two-storey-dollhouse-house-bedrooms-living.jpg", "original": "images (14).jpg", "alt": "Two-storey dollhouse view of a house with bedrooms upstairs and living room with orange sofa downstairs", "caption": "Two-storey dollhouse — bedrooms and living room", "room": "bedroom", "kind": "render", "design_id": 4},
    {"file": "white-minimalist-apartment-3d-plan.jpg", "original": "images (15).jpg", "alt": "White minimalist 3D apartment plan with living room, bedroom, kitchen and bathroom", "caption": "White minimalist apartment, 3D plan", "room": "living", "kind": "plan", "design_id": None},
    {"file": "small-apartment-3d-bedroom-kitchen-living.jpg", "original": "images (16).jpg", "alt": "Small apartment 3D view with bedroom, open kitchen and living room in warm wood tones", "caption": "Small apartment in warm wood tones", "room": "living", "kind": "interior", "design_id": 6},
    {"file": "top-down-apartment-plan-dining-living.jpg", "original": "images (17).jpg", "alt": "Top-down view of an apartment floor plan with dining table, living room, kitchen and stairs", "caption": "Top-down apartment — dining and living", "room": "living", "kind": "plan", "design_id": None},
    {"file": "labelled-single-storey-dollhouse-house.jpg", "original": "images (18).jpg", "alt": "Labelled dollhouse view of a single-storey house with kitchen, bedrooms, office and living room", "caption": "Labelled single-storey dollhouse", "room": "", "kind": "plan", "design_id": 3},
    {"file": "two-storey-isometric-house-labelled-floors.jpg", "original": "images (19).jpg", "alt": "Isometric two-storey house plan with labelled upper and ground floors, bedrooms, kitchen and living room", "caption": "Two-storey house, labelled floors", "room": "", "kind": "plan", "design_id": 2},
    {"file": "luxury-modern-villa-pool-multi-level-cutaway.jpg", "original": "images (20).jpg", "alt": "Luxury modern villa cutaway with swimming pool, terraces and multi-level living spaces", "caption": "Luxury villa cutaway with pool", "room": "exterior", "kind": "render", "design_id": None},
    {"file": "labelled-two-storey-glass-house.jpg", "original": "images (21).jpg", "alt": "Labelled cutaway of a two-storey glass house with kitchen, living room, dining room and bedrooms", "caption": "Labelled two-storey glass house", "room": "kitchen", "kind": "render", "design_id": None},
    {"file": "futuristic-curved-pod-house.jpg", "original": "images (22).jpg", "alt": "Futuristic curved pod house with three glowing levels, bedrooms and living spaces", "caption": "Futuristic curved pod house", "room": "exterior", "kind": "render", "design_id": None},
    {"file": "top-down-three-bedroom-apartment-plan.jpg", "original": "images (23).jpg", "alt": "Top-down floor plan of a three-bedroom apartment with kitchen, dining room and living room", "caption": "Top-down plan — three-bedroom apartment", "room": "", "kind": "plan", "design_id": None},
    {"file": "3d-apartment-living-dining-bedrooms.jpg", "original": "images (24).jpg", "alt": "3D apartment view with living room, dining area and bedrooms on a dark background", "caption": "3D apartment — living, dining and bedrooms", "room": "dining", "kind": "interior", "design_id": None},
    {"file": "top-down-3d-house-plan-bedrooms-garden.jpg", "original": "images (25).jpg", "alt": "Top-down 3D house plan with multiple bedrooms, living room, kitchen and garden", "caption": "Top-down 3D house plan with garden", "room": "", "kind": "plan", "design_id": 7},
    {"file": "3d-floor-plan-dark-background-blueprint.jpg", "original": "images (26).jpg", "alt": "3D floor plan on a dark background with blueprint and living room detail views", "caption": "3D floor plan with blueprint details", "room": "", "kind": "plan", "design_id": None},
    {"file": "small-top-down-apartment-plan.jpg", "original": "images (27).jpg", "alt": "Small top-down apartment floor plan with living room, kitchen, bedroom and bathroom", "caption": "Small apartment, top-down plan", "room": "bathroom", "kind": "plan", "design_id": None},
    {"file": "angular-modern-house-trees-top-view.jpg", "original": "images (28).jpg", "alt": "Angular modern house surrounded by trees, top view showing bedrooms, living room and kitchen", "caption": "Angular modern house among trees, top view", "room": "exterior", "kind": "exterior", "design_id": 5},
    {"file": "large-house-pool-top-down-cutaway-garden.jpg", "original": "images (29).jpg", "alt": "Large house with swimming pool, top-down cutaway showing bedrooms, living areas and garden", "caption": "Large house with pool, top-down cutaway", "room": "exterior", "kind": "render", "design_id": None},
    {"file": "before-after-living-room-sketch-furnished.jpg", "original": "images (30).jpg", "alt": "Before and after living room design, grey sketch on the left and warm furnished living room on the right", "caption": "Before and after — living room, sketch to furnished", "room": "living", "kind": "before-after", "design_id": None},
    {"file": "modern-two-storey-loft-house-glass.jpg", "original": "images (31).jpg", "alt": "Modern two-storey loft house with glass walls, dining room, living room and loft bedroom", "caption": "Modern two-storey loft house, glass walls", "room": "living", "kind": "render", "design_id": None},
    {"file": "2d-floor-plan-3d-interior-split-view.jpg", "original": "images (32).jpg", "alt": "Split view of a house with a 2D floor plan on top and a 3D interior view below", "caption": "Split view — 2D plan above, 3D interior below", "room": "", "kind": "plan", "design_id": None},
    {"file": "realistic-3d-apartment-cutaway-visualisation.webp", "original": "Realistic3DVisualization.webp", "alt": "Realistic 3D visualisation of an apartment cutaway with brick and teal interior walls", "caption": "Realistic 3D apartment cutaway", "room": "living", "kind": "render", "design_id": None},
    {"file": "modern-house-exterior-pool-3d-render.webp", "original": "plan7-src-p03-edited.webp", "alt": "Modern house exterior 3D render with swimming pool, patio and lawn", "caption": "Modern house exterior with pool, 3D render", "room": "exterior", "kind": "render", "design_id": None},
]

BY_DESIGN = {p["design_id"]: p for p in REAL_PHOTOS if p["design_id"]}
INTERIOR = [p for p in REAL_PHOTOS if p["kind"] == "interior" or p["room"] in ("kitchen", "bedroom", "bathroom", "dining")]
RENDERS = [p for p in REAL_PHOTOS if p["kind"] == "render"]
BEFORE_AFTER = [p for p in REAL_PHOTOS if p["kind"] == "before-after"]


# One card per room for the "Design every room inside" section.
ROOM_CARDS = [
    {"room": "Living Room", "file": "top-down-apartment-plan-dining-living.jpg", "alt": "Top-down view of an apartment floor plan with dining table, living room, kitchen and stairs", "caption": "Living room — open plan with dining space", "prompt": "Design a modern living room with an open dining space"},
    {"room": "Kitchen", "file": "isometric-3d-interior-kitchen-living-room.jpg", "alt": "Isometric 3D interior of a house showing kitchen, living room and dining area with autumn trees outside", "caption": "Kitchen — open plan, island and dining", "prompt": "Design a modern open kitchen with an island"},
    {"room": "Bedroom", "file": "three-storey-house-cutaway-bedrooms.jpg", "alt": "Cutaway 3D view of a three-storey house with bedrooms, living rooms and staircase", "caption": "Bedroom — calm, light-filled sleeping space", "prompt": "Design a calm modern bedroom"},
    {"room": "Bathroom", "file": "small-top-down-apartment-plan.jpg", "alt": "Small top-down apartment floor plan with living room, kitchen, bedroom and bathroom", "caption": "Bathroom — compact, bright and practical", "prompt": "Design a compact modern bathroom"},
    {"room": "Dining Room", "file": "3d-apartment-living-dining-bedrooms.jpg", "alt": "3D apartment view with living room, dining area and bedrooms on a dark background", "caption": "Dining room — made for family meals", "prompt": "Design a warm dining room for family meals"},
    {"room": "Home Office", "file": "labelled-single-storey-dollhouse-house.jpg", "alt": "Labelled dollhouse view of a single-storey house with kitchen, bedrooms, office and living room", "caption": "Home office — a quiet corner to work", "prompt": "Design a small home office with built-in shelves"},
]

# "Who it's for" strip — all links are existing pages on this site.
USE_CASES = [
    {"title": "First-time home builders", "text": "Your first house, planned step by step.", "href": "/topic/modern-house-design"},
    {"title": "Small & compact plots", "text": "Smart plans for 20x30 and 30x40 plots.", "href": "/topic/small-house-design"},
    {"title": "Village & low-cost homes", "text": "Budget-friendly plans that still feel like home.", "href": "/topic/low-cost-village-house-design"},
    {"title": "Duplex & multi-floor homes", "text": "Two and three floors, planned around the stairs.", "href": "/topic/duplex-house-design"},
    {"title": "Vastu & facing-led planning", "text": "North, east, south or west facing — your call.", "href": "/topic/village-house-design"},
    {"title": "Architects & contractors", "text": "A fast concept stage before the drawings.", "href": "/builder"},
]
