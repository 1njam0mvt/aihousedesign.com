"""Workbench content — Section 1: Interior design (child A).

Pure data only: dicts, tuples and strings. No imports of site modules,
no side effects on import. Parent merges WORKBENCH / PAGE_ADDITIONS /
ALIASES_ADD / COMPARISON_ADD / MENU_FIXES / IMAGES_NEEDED into
core/site_sections.py and renders them through templates/site_section.html.

Honesty rules applied throughout (see BUILD-PLAN.md):
- True same-room before/after pairs (Dec 2026, owner-supplied, watermark-
  cleaned): each of the 11 interior sections has its own verified pair(s)
  — 24 pairs in docs/PHOTO-SOURCES.md §§D–N and CLEAN-SWAP-SECTION.md
  §4. A slider renders only where such a pair exists; pages with no pair
  (window, flooring, ceiling, wall, decor, room-design-concept) show a
  single hero photo and no slider. No pair is reused across sections and
  no pair is invented. (The Dec 2026 transitions audit,
  TRANSITIONS-AUDIT.md, verifies all 34 workbench pages.)
- The demo-repo copy said an uploaded photo "stays in your browser / is
  never uploaded". That is not true once Generate is wired to the real
  Pollinations photo workflow, so this module says instead that a photo is
  sent to the image service only when the visitor presses Generate, to make
  their concept. Badges and FAQs use that wording throughout.
- No prices, testimonials, reviews or stats are invented anywhere.
- All photo_preset labels were verified against PHOTO_TASKS in
  core/design_directory.py (2026-12-24). No photo_preset is None.
- No new images are needed: every image referenced below already exists
  on disk (verified with ls). IMAGES_NEEDED is empty.
"""

# Shared option sets (the demo-repo interior page's pickers).
STYLES = (
    "Modern", "Traditional", "Minimalist", "Scandinavian",
    "Mid-Century", "Industrial", "Coastal", "Japandi",
)
ROOM_TYPES = (
    "Living Room", "Kitchen", "Bedroom", "Bathroom", "Dining Room",
    "Home Office", "Kids Room", "Hallway", "Balcony", "Pooja Room",
    "Laundry Room", "Guest Room",
)

# Room-type tiles (Dec 2026, competitor pattern): the "Choose a room type"
# modal shows one real photo per room type, from the owner's own images.
# Hallway and Pooja Room have no fitting photo in the batch — their tiles
# carry no image and render as label-only tiles in the grid (never a
# wrong-room photo, never a grey blank box). Supply those two photos and
# they become image tiles.
ROOM_TYPE_TILES = (
    {"label": "Living Room", "image": "img/tools/user-interior-after.webp",
     "alt": "Furnished living room"},
    {"label": "Kitchen", "image": "img/tools/user-kitchen-dark.webp",
     "alt": "Dark modern kitchen"},
    {"label": "Bedroom", "image": "img/tools/user-bedroom-beige.webp",
     "alt": "Bedroom in warm beige"},
    {"label": "Bathroom", "image": "img/tools/user-bathroom-renovated-marble.webp",
     "alt": "Renovated bathroom with marble walls"},
    {"label": "Dining Room", "image": "img/tools/user-generator-dining-set.webp",
     "alt": "Dining table and chairs set"},
    {"label": "Home Office", "image": "img/tools/user-generator-chair-office.webp",
     "alt": "Office chair at a desk"},
    {"label": "Kids Room", "image": "img/tools/user-bedroom-messy-kids.webp",
     "alt": "Kids bedroom"},
    {"label": "Hallway", "image": None,
     "alt": "Hallway — no fitting photo in this batch yet"},
    {"label": "Balcony", "image": "img/tools/user-garden-balcony.webp",
     "alt": "Balcony with plants"},
    {"label": "Pooja Room", "image": None,
     "alt": "Pooja room — no fitting photo in this batch yet"},
    {"label": "Laundry Room", "image": "img/tools/user-bathroom-compact-laundry.webp",
     "alt": "Compact laundry corner"},
    {"label": "Guest Room", "image": "img/tools/user-generator-bedroom-japandi.webp",
     "alt": "Guest bedroom in Japandi style"},
)
DESIGN_MODES = (
    "Redesign", "Furniture Placement", "Empty Room", "Christmas Decor",
)

# The site's one true same-room pair, reused (and labelled as such) wherever
# a page has no pair of its own.
INTERIOR_BEFORE = "img/features/interior-design-before-1200.webp"
INTERIOR_AFTER = "img/features/interior-design-after-1200.webp"

# User-supplied photos (24 Dec 2026) — used ONLY on /features/interior-design.
# 1.webp/2.webp are the same living room empty, then furnished: a true
# same-room pair that replaces the pair above on that one page. The pair
# above stays in use on the tour page and the finish preview, which the
# user did not send images for. (The declutter page used to reuse it
# reversed; since 24 Dec 2026 it uses the owner's own cleaner pairs
# below instead.)
USER_INTERIOR_BEFORE = "img/tools/user-interior-before.webp"
USER_INTERIOR_AFTER = "img/tools/user-interior-after.webp"
USER_INTERIOR_CREAM = "img/tools/user-interior-cream.webp"
USER_ROOM_SCAN = "img/tools/user-room-scan.webp"
# 5.webp/6.webp cropped into 18 tiles (384x288 each) for the styles grid.
USER_STYLE_TILES = (
    ("img/tools/user-style-01.webp", "Scandinavian"),
    ("img/tools/user-style-02.webp", "Boho"),
    ("img/tools/user-style-03.webp", "Japandi"),
    ("img/tools/user-style-04.webp", "Minimalist"),
    ("img/tools/user-style-05.webp", "Mid-Century"),
    ("img/tools/user-style-06.webp", "Modern"),
    ("img/tools/user-style-07.webp", "Coastal"),
    ("img/tools/user-style-08.webp", "Rustic"),
    ("img/tools/user-style-09.webp", "Contemporary"),
    ("img/tools/user-style-10.webp", "Curved modern"),
    ("img/tools/user-style-11.webp", "Sectional contemporary"),
    ("img/tools/user-style-12.webp", "Modern luxe"),
    ("img/tools/user-style-13.webp", "Moody industrial"),
    ("img/tools/user-style-14.webp", "Bright Scandinavian"),
    ("img/tools/user-style-15.webp", "Japandi calm"),
    ("img/tools/user-style-16.webp", "Warm mid-century"),
    ("img/tools/user-style-17.webp", "Industrial brick"),
    ("img/tools/user-style-18.webp", "Boho rattan"),
)

# Design Style modal tiles (Dec 2026 interior rebuild): the same 18 real
# style photos as the styles grid above, with alt text verified against
# each photo (contact sheet, 2026-12-26). Labels match USER_STYLE_TILES
# exactly. The competitor shows 22 styles; we use our 18 real style
# photos and do not invent photos for styles we do not have.
USER_STYLE_TILE_ALTS = (
    "Light wood sideboard, white sofa and botanical prints in a Scandinavian living room",
    "Rattan cabinet, macramé and hanging plants in a boho living room",
    "Light slatted wood sideboard and bonsai in a Japandi living room",
    "Cream curved sofa in a plain minimalist living room",
    "Walnut sideboard and tan leather sofa in a mid-century living room",
    "Grey sectional and dark wood sideboard in a modern living room",
    "White slipcovered sofa and pale blue cushions in a coastal living room",
    "Dark wood sideboard and grey-brown sofa in a rustic living room",
    "Curved white sofa in a contemporary living room",
    "Curved white sofa and round coffee tables in a modern living room",
    "Large L-shaped sectional in a contemporary living room",
    "Dark grey sectional and marble coffee table in a modern luxe living room",
    "Dark walls and brown leather sectional in a moody industrial living room",
    "Bright white room with light grey sofa and plants",
    "Light wood and white sofa in a calm Japandi living room",
    "Tan leather sofa and warm wood in a mid-century living room",
    "Exposed brick and brown leather sofa in an industrial living room",
    "Rattan coffee table, macramé and plants in a boho living room",
)
USER_STYLE_MODAL_TILES = tuple(
    {"label": label, "image": image, "alt": alt}
    for (image, label), alt in zip(USER_STYLE_TILES, USER_STYLE_TILE_ALTS)
)

# Elements modal tiles (Dec 2026 interior rebuild): the competitor's
# "Choose Elements" modal has 114 tiles across 11 room tabs. We have no
# interior-element photos and no tabbed-modal mechanism, so this is the
# 9-item Living Room set only, label-only (no image key) — never a
# wrong-room photo. Full parity needs owner images and a tabbed modal.
INTERIOR_ELEMENT_TILES = (
    {"label": "Shelving"},
    {"label": "Coffee Table"},
    {"label": "Rug"},
    {"label": "Armchair"},
    {"label": "Plants"},
    {"label": "Sofa"},
    {"label": "Curtains"},
    {"label": "Floor Lamp"},
    {"label": "Side Table"},
)

# User-supplied photos (24 Dec 2026) — used ONLY on
# /features/tools/cabinet-design. Three batches, 22 images total.
# Batch 1 (9): 1_cabinate.webp/2_cabinet.webp are the SAME bathroom
# vanity in white, then natural wood — a true finish-change pair.
# 7.webp/8.webp are the SAME kitchen before and after renovation.
# Batch 2 (5): 11.webp/12.webp are the SAME vanity in oak, then white
# with a marble top; 13.webp/14.webp are the SAME closet, wire
# shelving before and built-in wardrobes after. 10.webp is an extra
# kitchen example. No file is used on any other page. The explore
# grid below is a plain list — the next batch appends cards (and
# extra_sliders entries) to it with no template rework.
USER_CABINET_VANITY_WHITE = "img/tools/user-cabinet-vanity-white.webp"
USER_CABINET_VANITY_WOOD = "img/tools/user-cabinet-vanity-wood.webp"
USER_CABINET_CLOSET_WALKIN = "img/tools/user-cabinet-closet-walkin.webp"
USER_CABINET_KITCHEN_MODERN = "img/tools/user-cabinet-kitchen-modern.webp"
USER_CABINET_KITCHEN_FARMHOUSE = "img/tools/user-cabinet-kitchen-farmhouse.webp"
USER_CABINET_BUILTIN_FIREPLACE = "img/tools/user-cabinet-builtin-fireplace.webp"
USER_CABINET_KITCHEN_OLD = "img/tools/user-cabinet-kitchen-old.webp"
USER_CABINET_KITCHEN_RENOVATED = "img/tools/user-cabinet-kitchen-renovated.webp"
USER_CABINET_KITCHEN_DARKWOOD = "img/tools/user-cabinet-kitchen-darkwood.webp"
USER_CABINET_KITCHEN_CREAM_OAK = "img/tools/user-cabinet-kitchen-cream-oak.webp"
USER_CABINET_VANITY_OAK = "img/tools/user-cabinet-vanity-oak.webp"
USER_CABINET_VANITY_WHITE2 = "img/tools/user-cabinet-vanity-white2.webp"
USER_CABINET_CLOSET_WIRE = "img/tools/user-cabinet-closet-wire.webp"
USER_CABINET_CLOSET_BUILTIN = "img/tools/user-cabinet-closet-builtin.webp"
# Batch 3 (8 more, 24 Dec 2026) — 22 cabinet images total. 15/16 are
# the SAME fireplace wall, bare then built-in; 17/18 are the SAME
# laundry room, wire shelves then built-in mudroom cabinets. 19–22 are
# extra example cards (kitchen, vanity, closet, fireplace built-ins).
USER_CABINET_FIREPLACE_WALL_BEFORE = "img/tools/user-cabinet-fireplace-wall-before.webp"
USER_CABINET_FIREPLACE_BUILTIN = "img/tools/user-cabinet-fireplace-builtin.webp"
USER_CABINET_LAUNDRY_WIRE = "img/tools/user-cabinet-laundry-wire.webp"
USER_CABINET_LAUNDRY_BUILTIN = "img/tools/user-cabinet-laundry-builtin.webp"
USER_CABINET_KITCHEN_WHITE_ISLAND = "img/tools/user-cabinet-kitchen-white-island.webp"
USER_CABINET_VANITY_GOLD = "img/tools/user-cabinet-vanity-gold.webp"
USER_CABINET_CLOSET_WHITE_ISLAND = "img/tools/user-cabinet-closet-white-island.webp"
USER_CABINET_FIREPLACE_BUILTIN_LIT = "img/tools/user-cabinet-fireplace-builtin-lit.webp"
# Extra before/after pairs for the cabinet page, rendered by the
# template's extra_sliders section (one slider per entry, in order).
# Append a dict here to add another pair — no template change needed.
USER_CABINET_EXTRA_SLIDERS = (
    {
        "title": "The same vanity, white to wood",
        "lead": "One vanity, two finishes — white with a marble top and gold handles, then natural wood with silver knobs. A finish change is exactly what this tool does.",
        "before": USER_CABINET_VANITY_WHITE,
        "after": USER_CABINET_VANITY_WOOD,
        "before_alt": "Bathroom vanity in white with a marble top and gold handles",
        "after_alt": "The same vanity in natural wood with silver knobs",
    },
    {
        "title": "A dated kitchen, renovated",
        "lead": "The same kitchen, oak cabinets and all, before and after the renovation.",
        "before": USER_CABINET_KITCHEN_OLD,
        "after": USER_CABINET_KITCHEN_RENOVATED,
        "before_alt": "Dated oak kitchen with a white fridge, before renovation",
        "after_alt": "The same kitchen renovated, flat matte cabinets and a white worktop",
    },
    {
        "title": "A wire-shelved closet, built in",
        "lead": "The same closet through the same doorway — wire shelves first, built-in wardrobes after.",
        "before": USER_CABINET_CLOSET_WIRE,
        "after": USER_CABINET_CLOSET_BUILTIN,
        "before_alt": "Walk-in closet with wire shelving and clothes on hangers",
        "after_alt": "The same closet renovated into built-in white and wood wardrobes with a centre island",
    },
    {
        "title": "A bare fireplace wall, built in",
        "lead": "The same wall, one chair and the same rug — bare first, then floor-to-ceiling bookshelves and cabinets around the fireplace.",
        "before": USER_CABINET_FIREPLACE_WALL_BEFORE,
        "after": USER_CABINET_FIREPLACE_BUILTIN,
        "before_alt": "Bare living-room wall with a fireplace, one chair and a lamp",
        "after_alt": "The same wall with built-in white bookshelves and cabinets around the fireplace",
    },
    {
        "title": "Wire laundry shelves, built into a mudroom",
        "lead": "The same laundry room, same floor tiles — bare wire shelves first, then built-in white and wood cabinets with a bench and shoe cubbies.",
        "before": USER_CABINET_LAUNDRY_WIRE,
        "after": USER_CABINET_LAUNDRY_BUILTIN,
        "before_alt": "Laundry room with bare wire shelves and storage bins",
        "after_alt": "The same laundry room renovated into built-in white and wood mudroom cabinets with a bench, baskets and shoe cubbies",
    },
)

# User-supplied photos (24 Dec 2026) — used ONLY on
# /features/declutter-empty-room (AI Room Cleaner). 8 images, four
# verified true same-room pairs. The cleaner REMOVES furniture, so
# every pair runs the other way round from the interior/cabinet
# pairs: Before = FURNISHED, After = EMPTY. 2.webp/1.webp are the
# SAME living room furnished, then empty (the MAIN slider, matching
# the owner's target screenshot); 4.webp/3.webp the SAME sage-green
# room; 6.webp/5.webp the SAME open-plan kitchen and living room;
# 8.webp/7.webp the SAME sea-view room. No file is used on any other
# page. All eight were watermark-cleaned (see docs/PHOTO-SOURCES.md
# section F) before they were copied into static/img/tools/.
USER_CLEANER_LIVING_FURNISHED = "img/tools/user-cleaner-living-furnished.webp"
USER_CLEANER_LIVING_EMPTY = "img/tools/user-cleaner-living-empty.webp"
USER_CLEANER_SAGE_FURNISHED = "img/tools/user-cleaner-sage-furnished.webp"
USER_CLEANER_SAGE_EMPTY = "img/tools/user-cleaner-sage-empty.webp"
USER_CLEANER_OPENPLAN_FURNISHED = "img/tools/user-cleaner-openplan-furnished.webp"
USER_CLEANER_OPENPLAN_EMPTY = "img/tools/user-cleaner-openplan-empty.webp"
USER_CLEANER_SEAVIEW_FURNISHED = "img/tools/user-cleaner-seaview-furnished.webp"
USER_CLEANER_SEAVIEW_EMPTY = "img/tools/user-cleaner-seaview-empty.webp"
# Extra before/after pairs for the cleaner page, rendered by the
# template's extra_sliders section (one slider per entry, in order).
# Append a dict here to add another pair — no template change needed.
# Direction is always furnished -> empty: this tool removes furniture.
USER_CLEANER_EXTRA_SLIDERS = (
    {
        "title": "A sage-green room, cleared",
        "lead": "The same room, the same light through the same windows — grey sofas, rug and plant first, then just the room.",
        "before": USER_CLEANER_SAGE_FURNISHED,
        "after": USER_CLEANER_SAGE_EMPTY,
        "before_alt": "Sage-green living room furnished with grey sofas, a round coffee table and a plant",
        "after_alt": "The same sage-green room empty, light wood floor and three art frames kept",
    },
    {
        "title": "An open-plan kitchen and living room, cleared",
        "lead": "The same open-plan room — sectional, coffee table and island stools first, then the empty floor and the same white kitchen.",
        "before": USER_CLEANER_OPENPLAN_FURNISHED,
        "after": USER_CLEANER_OPENPLAN_EMPTY,
        "before_alt": "Open-plan kitchen and living room furnished with a grey sectional, black coffee table and island stools",
        "after_alt": "The same open-plan room empty, dark wood floor and white kitchen kept",
    },
    {
        "title": "A sea-view room, cleared",
        "lead": "The same room with the same view — dark sofas and TV unit first, then the empty room and the windows.",
        "before": USER_CLEANER_SEAVIEW_FURNISHED,
        "after": USER_CLEANER_SEAVIEW_EMPTY,
        "before_alt": "Sea-view living room furnished with dark sofas and a TV on a white unit",
        "after_alt": "The same sea-view room empty, dark feature wall and tiled floor kept",
    },
)

# User-supplied photos (24 Dec 2026) — used ONLY on
# /features/tools/furniture-replacement. 10 images, five verified
# true same-room pairs. Both sides are furnished — Before = OLD
# furniture, After = NEW furniture in the same room. 2.webp/1.webp
# are the SAME living room, old olive sofas then new grey leather
# (the MAIN slider); 3.webp/4.webp the SAME coffered-ceiling room,
# dark sofa and green chairs then cream sofa and tan chairs;
# 5.webp/6.webp the SAME stone-fireplace room, burgundy velvet
# chairs then leather and beige armchairs; 7.webp/8.webp the SAME
# bedroom, black metal bed then navy velvet bed; 9.webp/10.webp the
# SAME kitchen, white gloss cabinets then natural wood cabinets.
# No file is used on any other page. All ten were watermark-cleaned
# (see docs/PHOTO-SOURCES.md section G) before they were copied into
# static/img/tools/.
USER_FURNITURE_LIVING_OLD = "img/tools/user-furniture-living-old.webp"
USER_FURNITURE_LIVING_NEW = "img/tools/user-furniture-living-new.webp"
USER_FURNITURE_COFFERED_OLD = "img/tools/user-furniture-coffered-old.webp"
USER_FURNITURE_COFFERED_NEW = "img/tools/user-furniture-coffered-new.webp"
USER_FURNITURE_FIREPLACE_OLD = "img/tools/user-furniture-fireplace-old.webp"
USER_FURNITURE_FIREPLACE_NEW = "img/tools/user-furniture-fireplace-new.webp"
USER_FURNITURE_BEDROOM_OLD = "img/tools/user-furniture-bedroom-old.webp"
USER_FURNITURE_BEDROOM_NEW = "img/tools/user-furniture-bedroom-new.webp"
USER_FURNITURE_KITCHEN_WHITE = "img/tools/user-furniture-kitchen-white.webp"
USER_FURNITURE_KITCHEN_WOOD = "img/tools/user-furniture-kitchen-wood.webp"
# Extra before/after pairs for the furniture page, rendered by the
# template's extra_sliders section (one slider per entry, in order).
# Append a dict here to add another pair — no template change needed.
# Direction is always old furniture -> new furniture, same room.
USER_FURNITURE_EXTRA_SLIDERS = (
    {
        "title": "A coffered-ceiling room, refurnished",
        "lead": "The same room, same ceiling, shelves and French doors — dark sofa and green chairs first, then a cream sofa and tan leather chairs.",
        "before": USER_FURNITURE_COFFERED_OLD,
        "after": USER_FURNITURE_COFFERED_NEW,
        "before_alt": "Coffered-ceiling living room with a dark grey sofa, green and brown leather chairs and a wicker coffee table",
        "after_alt": "The same room with a cream sofa, tan leather chairs, a light wood coffee table and a brown ottoman",
    },
    {
        "title": "A fireplace room, refurnished",
        "lead": "The same stone fireplace and blue built-in shelves — burgundy velvet chairs first, then a leather armchair and a beige one.",
        "before": USER_FURNITURE_FIREPLACE_OLD,
        "after": USER_FURNITURE_FIREPLACE_NEW,
        "before_alt": "Stone-fireplace living room with two burgundy velvet chairs and a glass coffee table",
        "after_alt": "The same room with a brown leather armchair, a beige armchair and a dark wood coffee table",
    },
    {
        "title": "A bedroom, refurnished",
        "lead": "The same bedroom, same window and wood floor — black metal bed and grey linen first, then a navy velvet bed with dark blue curtains.",
        "before": USER_FURNITURE_BEDROOM_OLD,
        "after": USER_FURNITURE_BEDROOM_NEW,
        "before_alt": "Bedroom with a black metal bed frame, grey linen bedding and sheer white curtains",
        "after_alt": "The same bedroom with a navy velvet upholstered bed, navy bedding, dark blue curtains and a brass nightstand",
    },
    {
        "title": "The same kitchen, white to wood",
        "lead": "The same kitchen, same window, sink, hob and oven — white gloss cabinets and a steel worktop first, then natural wood cabinets and a white worktop.",
        "before": USER_FURNITURE_KITCHEN_WHITE,
        "after": USER_FURNITURE_KITCHEN_WOOD,
        "before_alt": "Kitchen with white gloss cabinets and a stainless steel countertop",
        "after_alt": "The same kitchen with natural wood cabinets, a white countertop and hanging pans",
    },
)

# User-supplied photos (24 Dec 2026) — used ONLY on
# /features/tools/furniture-generator. 16 images in two batches
# (8 + 8), "for now" — more may follow. Exactly ONE true pair
# exists: 1.webp/2.webp are the SAME living room empty, then
# furnished with burnt-orange sofas (the MAIN slider, empty ->
# furnished — this tool GENERATES furniture into an empty room).
# The other 14 are single concept/product images for the concepts
# gallery below the workbench — never before/after pairs. In
# particular 4.webp and 7.webp are the SAME chair design in two
# colours (dark brown leather vs tan leather): colour variants, NOT
# a before/after pair — they must never be slider-paired. No file
# is used on any other page. All sixteen were watermark-cleaned
# (see docs/PHOTO-SOURCES.md section H) before they were copied
# into static/img/tools/.
USER_GENERATOR_ROOM_EMPTY = "img/tools/user-generator-room-empty.webp"
USER_GENERATOR_ROOM_FURNISHED = "img/tools/user-generator-room-furnished.webp"
USER_GENERATOR_CONCEPT_BLUEPRINT = "img/tools/user-generator-concept-blueprint.webp"
USER_GENERATOR_CHAIR_BROWN = "img/tools/user-generator-chair-brown.webp"
USER_GENERATOR_SOFA_BOUCLE = "img/tools/user-generator-sofa-boucle.webp"
USER_GENERATOR_CHAIR_TEDDY = "img/tools/user-generator-chair-teddy.webp"
USER_GENERATOR_CHAIR_TAN = "img/tools/user-generator-chair-tan.webp"
USER_GENERATOR_SOFA_SAGE = "img/tools/user-generator-sofa-sage.webp"
USER_GENERATOR_SOFA_BEIGE = "img/tools/user-generator-sofa-beige.webp"
USER_GENERATOR_SOFA_LEATHER = "img/tools/user-generator-sofa-leather.webp"
USER_GENERATOR_CHAIR_OFFICE = "img/tools/user-generator-chair-office.webp"
USER_GENERATOR_CHAIR_DINING = "img/tools/user-generator-chair-dining.webp"
USER_GENERATOR_BEDROOM_JAPANDI = "img/tools/user-generator-bedroom-japandi.webp"
USER_GENERATOR_BEDROOM_FUTURISTIC = "img/tools/user-generator-bedroom-futuristic.webp"
USER_GENERATOR_MEDIA_CONSOLE = "img/tools/user-generator-media-console.webp"
USER_GENERATOR_DINING_SET = "img/tools/user-generator-dining-set.webp"
# Furniture concepts gallery for the generator page, rendered by the
# template's styles section (one tile per entry, in order). A plain
# data list on purpose: to add a later owner image for this section,
# copy the file into static/img/tools/ and append a (src, label, alt)
# tuple here — no template change needed. The third element is the
# tile's alt text; the interior page's 2-tuples keep the old
# "<label> living room" alt. No count is promised anywhere in the
# page copy — the gallery grows as the owner sends more images.
USER_GENERATOR_CONCEPTS = (
    (USER_GENERATOR_CONCEPT_BLUEPRINT, "Blueprint concept",
     "Living room with a holographic 3D house projection over a blueprint on the coffee table"),
    (USER_GENERATOR_CHAIR_BROWN, "Dark leather chair",
     "Dark brown leather wingback lounge chair on a chrome disc base"),
    (USER_GENERATOR_SOFA_BOUCLE, "Bouclé sofa",
     "Cream bouclé curved sofa with a travertine coffee table"),
    (USER_GENERATOR_CHAIR_TEDDY, "Teddy-bear chair",
     "Transparent teddy-bear chair filled with flowers and fairy lights"),
    (USER_GENERATOR_CHAIR_TAN, "Tan leather chair",
     "Tan leather lounge chair with black metal legs"),
    (USER_GENERATOR_SOFA_SAGE, "Sage linen sofa",
     "Sage green three-seater linen sofa"),
    (USER_GENERATOR_SOFA_BEIGE, "Beige linen sofa",
     "Beige linen sofa in a bright living room with a round wood coffee table"),
    (USER_GENERATOR_SOFA_LEATHER, "Brown leather sofa",
     "Brown leather sofa with black abstract art and a concrete floor"),
    (USER_GENERATOR_CHAIR_OFFICE, "Office chair",
     "Black mesh ergonomic office chair"),
    (USER_GENERATOR_CHAIR_DINING, "Dining chair",
     "Walnut dining chair with a grey cushion"),
    (USER_GENERATOR_BEDROOM_JAPANDI, "Japandi bedroom",
     "Japandi bedroom with a light wood platform bed, tatami mats and a paper lantern"),
    (USER_GENERATOR_BEDROOM_FUTURISTIC, "Smart bed",
     "Futuristic smart bed with blue LED lighting and holographic displays"),
    (USER_GENERATOR_MEDIA_CONSOLE, "Media console",
     "Wall-mounted TV with a dark grey floating media console"),
    (USER_GENERATOR_DINING_SET, "Oak dining set",
     "Light oak dining table with four chairs"),
)

# /features/tools/furniture-visualizer. 6 images, all owner-supplied
# 24 Dec 2026. Exactly ONE true pair exists: 1.webp/2.webp are the
# SAME living room empty, then furnished with a green sofa, an oval
# wood coffee table and a tan leather chair (the MAIN slider,
# empty -> furnished — this tool VISUALIZES furniture in an empty
# room, so the slider runs empty -> furnished like the generator).
# The other 4 are single room visuals for the gallery below the
# workbench — never before/after pairs. No file is used on any other
# page. All six were watermark-cleaned (see docs/PHOTO-SOURCES.md
# section I) before they were copied into static/img/tools/.
USER_VISUALIZER_ROOM_EMPTY = "img/tools/user-visualizer-room-empty.webp"
USER_VISUALIZER_ROOM_FURNISHED = "img/tools/user-visualizer-room-furnished.webp"
USER_VISUALIZER_LIVING_GREEN = "img/tools/user-visualizer-living-green.webp"
USER_VISUALIZER_LIVING_PRODUCTS = "img/tools/user-visualizer-living-products.webp"
USER_VISUALIZER_CORNER_CHAIR = "img/tools/user-visualizer-corner-chair.webp"
USER_VISUALIZER_SELECT_CHAIR = "img/tools/user-visualizer-select-chair.webp"
# Furniture looks gallery for the visualizer page, rendered by the
# template's styles section (one tile per entry, in order). A plain
# data list on purpose: to add a later owner image for this section,
# copy the file into static/img/tools/ and append a (src, label, alt)
# tuple here — no template change needed. No count is promised
# anywhere in the page copy.
USER_VISUALIZER_EXAMPLES = (
    (USER_VISUALIZER_LIVING_GREEN, "Green sofa living room",
     "Living room with a green sofa, cream bouclé chair and rust chair by a grid window"),
    (USER_VISUALIZER_LIVING_PRODUCTS, "Sofa, chair and table set",
     "Living room with a green sofa, rust armchair and round wood coffee table, with a product strip of the three pieces"),
    (USER_VISUALIZER_CORNER_CHAIR, "Leather chair corner",
     "Living room corner with a tan leather swivel chair, black sideboard and arc floor lamp"),
    (USER_VISUALIZER_SELECT_CHAIR, "Pick a chair to swap",
     "Living room with a tan leather chair inside a dashed selection box, ready to replace"),
)

# /features/material-color-swap (Paint Color Visualizer). 12 images,
# all owner-supplied 24 Dec 2026, FINAL for this section. Exactly TWO
# true pairs exist: 1->2 (living room + kitchen, white walls -> sage
# green, the MAIN slider) and 7->8 (vaulted living room, white walls
# -> pale blue, the second slider). The vaulted room has ONE shared
# before (7) with FIVE colour variants (8, 9, 10, 11, 12) — it is
# presented as ONE slider (7->8) plus a colour picker strip, never as
# five separate sliders reusing the same before. The other 4 are
# single colour-example rooms for the gallery below the workbench —
# never before/after pairs. No file is used on any other page. All
# twelve were watermark-cleaned (see docs/PHOTO-SOURCES.md section J)
# before they were copied into static/img/tools/.
USER_PAINT_LIVING_WHITE = "img/tools/user-paint-living-white.webp"
USER_PAINT_LIVING_SAGE = "img/tools/user-paint-living-sage.webp"
USER_PAINT_BEDROOM_TERRACOTTA = "img/tools/user-paint-bedroom-terracotta.webp"
USER_PAINT_LIVING_SAGE_GREEN = "img/tools/user-paint-living-sage-green.webp"
USER_PAINT_KITCHEN_DARK = "img/tools/user-paint-kitchen-dark.webp"
USER_PAINT_LIVING_WHITE_GREY = "img/tools/user-paint-living-white-grey.webp"
USER_PAINT_VAULTED_WHITE = "img/tools/user-paint-vaulted-white.webp"
USER_PAINT_VAULTED_BLUE = "img/tools/user-paint-vaulted-blue.webp"
USER_PAINT_VAULTED_BEIGE = "img/tools/user-paint-vaulted-beige.webp"
USER_PAINT_VAULTED_SAGE = "img/tools/user-paint-vaulted-sage.webp"
USER_PAINT_VAULTED_MINT = "img/tools/user-paint-vaulted-mint.webp"
USER_PAINT_VAULTED_RED = "img/tools/user-paint-vaulted-red.webp"
# Colour Style tiles (target screenshot): the six colour stories for
# the panel picker. Each tile is an owner image — no tile image was
# invented. The tile labels are the prompt values ({color-style}).
# Default is Fresh Nature: the main slider shows the sage result, so
# the panel, the prompt and the slider agree on first render.
USER_PAINT_COLOR_STYLES = (
    {"label": "Ocean Breeze", "image": USER_PAINT_VAULTED_BLUE,
     "alt": "Vaulted living room with pale blue walls and a blue-grey sofa"},
    {"label": "Cozy Warmth", "image": USER_PAINT_VAULTED_BEIGE,
     "alt": "Vaulted living room with warm beige walls and a tan sofa"},
    {"label": "Fresh Nature", "image": USER_PAINT_LIVING_SAGE,
     "alt": "Living room and kitchen with a sage green wall"},
    {"label": "Urban Minimal", "image": USER_PAINT_LIVING_WHITE_GREY,
     "alt": "Living room with white walls and a grey sofa"},
    {"label": "Soft Pastels", "image": USER_PAINT_VAULTED_MINT,
     "alt": "Vaulted living room with a pale mint fireplace wall and a pink sofa"},
    {"label": "Bold Contrast", "image": USER_PAINT_VAULTED_RED,
     "alt": "Vaulted living room with a red sofa, black balcony railing and striped rug"},
)
# Vaulted-room colour variants for the picker strip under the second
# slider (template extra_sliders "variants"): (src, label, alt, dot).
# The before (7, white walls) is shared — it is the slider's Before
# side, never a strip thumb. The dot is the variant's wall colour,
# shown in the swatch row under the strip. Image 12 is a bolder
# restyle, not pure paint — the railing and rug change too — and its
# label/alt say so honestly.
USER_PAINT_VAULTED_VARIANTS = (
    (USER_PAINT_VAULTED_BLUE, "Pale blue",
     "Vaulted living room with pale blue walls and a blue-grey sofa", "#A9BECD"),
    (USER_PAINT_VAULTED_BEIGE, "Warm beige",
     "Vaulted living room with warm beige walls and a tan sofa", "#D9C4A6"),
    (USER_PAINT_VAULTED_SAGE, "Sage green",
     "Vaulted living room with a sage green fireplace wall and a sage sofa", "#8BA082"),
    (USER_PAINT_VAULTED_MINT, "Mint + pink",
     "Vaulted living room with a pale mint fireplace wall and a pink sofa", "#A9D1BE"),
    (USER_PAINT_VAULTED_RED, "Bold red",
     "Vaulted living room restyled with a red sofa, black balcony railing and a striped rug — a bolder restyle, not just paint", "#A63A2A"),
)
# Second slider for the paint page: the vaulted room, white -> pale
# blue, with the other four variants as a picker strip (see
# "variants" — the template renders the strip + swatch row under
# this slider). Only ONE vaulted slider exists: the shared before
# (7) is never repeated as five sliders.
USER_PAINT_EXTRA_SLIDERS = (
    {
        "title": "The same vaulted room, five colour stories",
        "lead": "One white-walled vaulted room, five paint directions. Pick a thumbnail or a colour dot below to swap the After side — the Before side never changes.",
        "before": USER_PAINT_VAULTED_WHITE,
        "after": USER_PAINT_VAULTED_BLUE,
        "before_alt": "Vaulted living room with white walls, a fireplace and a beige sofa",
        "after_alt": "The same room with pale blue walls and a blue-grey sofa",
        "variants": list(USER_PAINT_VAULTED_VARIANTS),
        "caption": "After: Pale blue",
    },
)
# Colour-example rooms for the gallery below the workbench (template
# styles section). A plain data list on purpose — append a tuple to
# grow it. No count is promised anywhere in the page copy.
USER_PAINT_EXAMPLES = (
    (USER_PAINT_BEDROOM_TERRACOTTA, "Terracotta bedroom",
     "Bedroom with terracotta walls, a white bed and white wardrobes"),
    (USER_PAINT_LIVING_SAGE_GREEN, "Sage living room",
     "Living room with pale sage walls and a dark green sofa"),
    (USER_PAINT_KITCHEN_DARK, "Dark luxury kitchen",
     "Luxury kitchen with dark wood, black marble and an ocean view"),
    (USER_PAINT_LIVING_WHITE_GREY, "White walls, grey sofa",
     "Living room with white walls, a grey sofa and a TV — ready for colour"),
)

# User-supplied photos (24 Dec 2026) — used ONLY on
# /features/tools/living-room-design. 5-ee1cd8a4.webp/6-2ec8871d.webp
# are the same room photographed twice — empty old room, then the SAME
# room renovated: the ONE true pair (the MAIN slider). 1, 2 and 4 are
# single living rooms (example cards only). 3-a70df8fb.webp is NOT used:
# it shows the same blue-sofa luxury room as the Luxury style tile
# (6-def6ed61.webp) from a different angle, so it is dropped to keep
# the no-duplicate rule — no room appears twice on the page. The 9
# style images (1-9ec9ace0..9-390873c6) are the Living Room Style grid
# tiles, one per style, in the screenshot's grid order. See
# docs/PHOTO-SOURCES.md section L and LIVING-ROOM-SECTION.md.
USER_LIVING_EMPTY_OLD = "img/tools/user-living-empty-old.webp"
USER_LIVING_RENOVATED = "img/tools/user-living-renovated.webp"
USER_LIVING_MODERN_WHITE = "img/tools/user-living-modern-white.webp"
USER_LIVING_GREY_SOFA = "img/tools/user-living-grey-sofa.webp"
USER_LIVING_ELEGANT_CREAM = "img/tools/user-living-elegant-cream.webp"
# Living Room Style tiles (target screenshot): the nine styles in the
# screenshot's grid order — Modern, Scandinavian, Minimalist /
# Industrial, Bohemian, Luxury / New Chinese, European, Mediterranean.
# Each tile is an owner image — no tile image was invented. The tile
# labels are the prompt values ({living-room-style}). Default is
# Modern: the main slider shows the renovated result, so the panel,
# the prompt and the slider agree on first render.
USER_LIVING_STYLE_TILES = (
    {"label": "Modern", "image": "img/tools/user-living-style-modern.webp",
     "alt": "Modern living room with a beige sofa, abstract art and a wood panel wall"},
    {"label": "Scandinavian", "image": "img/tools/user-living-style-scandinavian.webp",
     "alt": "Scandinavian living room with a grey sofa, wood armchair, floor lamp and plants"},
    {"label": "Minimalist", "image": "img/tools/user-living-style-minimalist.webp",
     "alt": "Minimalist living room with a grey sofa, marble coffee table and a wood panel wall"},
    {"label": "Industrial", "image": "img/tools/user-living-style-industrial.webp",
     "alt": "Industrial living room with concrete walls, a leather Chesterfield sofa and Edison bulbs"},
    {"label": "Bohemian", "image": "img/tools/user-living-style-bohemian.webp",
     "alt": "Bohemian living room with a mustard sofa, macramé, plants, rattan and a patterned rug"},
    {"label": "Luxury", "image": "img/tools/user-living-style-luxury.webp",
     "alt": "Luxury living room with a blue curved sofa, green marble wall, gold and a chandelier"},
    {"label": "New Chinese", "image": "img/tools/user-living-style-new-chinese.webp",
     "alt": "New Chinese living room with dark wood, a lantern, mountain painting, bonsai and a tea set"},
    {"label": "European", "image": "img/tools/user-living-style-european.webp",
     "alt": "European living room with a red velvet sofa, chandelier, portraits and a bookcase"},
    {"label": "Mediterranean", "image": "img/tools/user-living-style-mediterranean.webp",
     "alt": "Mediterranean living room with white plaster walls, arches, an olive tree and blue cushions"},
)
# Example living rooms for the gallery below the workbench (template
# styles section). A plain data list on purpose — append a tuple to
# grow it. No count is promised anywhere in the page copy. The
# blue-sofa luxury room is NOT listed here: it is already the Luxury
# style tile above, and no room appears twice on the page.
USER_LIVING_EXAMPLES = (
    (USER_LIVING_MODERN_WHITE, "Bright modern living room",
     "Bright modern living room with a white sectional, wood coffee table and a big grid window"),
    (USER_LIVING_GREY_SOFA, "Grey sofa living room",
     "Living room with a grey sofa and armchair, white walls and plants"),
    (USER_LIVING_ELEGANT_CREAM, "Elegant cream living room",
     "Elegant living room with a cream sofa, dark wood, chandelier and heavy curtains"),
)

# User-supplied photos (24 Dec 2026) — used ONLY on
# /use/ai-bedroom-design. 1-ecfbbd16.webp/2-7972b840.webp are the same
# room photographed twice — empty old bedroom, then the SAME room
# renovated: the ONE true pair (the MAIN slider). 3-7 are single
# bedrooms (example cards only). No two images from different rooms
# are combined anywhere. See docs/PHOTO-SOURCES.md section M and
# BEDROOM-SECTION.md.
USER_BEDROOM_EMPTY_OLD = "img/tools/user-bedroom-empty-old.webp"
USER_BEDROOM_RENOVATED = "img/tools/user-bedroom-renovated.webp"
USER_BEDROOM_MESSY_KIDS = "img/tools/user-bedroom-messy-kids.webp"
USER_BEDROOM_JAPANDI = "img/tools/user-bedroom-japandi.webp"
USER_BEDROOM_BEIGE = "img/tools/user-bedroom-beige.webp"
USER_BEDROOM_NIGHT_BLUE = "img/tools/user-bedroom-night-blue.webp"
USER_BEDROOM_MINIMALIST = "img/tools/user-bedroom-minimalist.webp"
# Example bedrooms for the gallery below the workbench (template
# styles section). A plain data list on purpose — append a tuple to
# grow it. No count is promised anywhere in the page copy.
USER_BEDROOM_EXAMPLES = (
    (USER_BEDROOM_MESSY_KIDS, "Messy kids bedroom",
     "Kids bedroom with an unmade bed, clothes on the floor and a doll on the shelf"),
    (USER_BEDROOM_JAPANDI, "Japandi bedroom",
     "Japandi bedroom with shoji screens, tatami and a low wood bed"),
    (USER_BEDROOM_BEIGE, "Beige bedroom",
     "Beige bedroom with an upholstered bed, armchair and a big window"),
    (USER_BEDROOM_NIGHT_BLUE, "Night bedroom, blue wall",
     "Modern night bedroom with a blue panel wall, city view and a pendant lamp"),
    (USER_BEDROOM_MINIMALIST, "Minimalist bedroom",
     "Minimalist bedroom in beige with a window seat and track lighting"),
)

# User-supplied photos (24 Dec 2026) — used ONLY on /use/ai-bathroom-design.
# 1-24ce590a.webp/2-308b468c.webp are the same room photographed twice —
# old empty bathroom, then the SAME room renovated: the ONE true pair (the
# MAIN slider). 3-6 are single bathrooms (example cards only, in the
# sections below the workbench). 1-32a7fd17..6-63335124 are the six
# Bathroom Elements modal tiles (picker thumbnails only — never pairs,
# never scroll-up singles). The Lighting modal reuses the kitchen's
# lighting tiles (USER_KITCHEN_LIGHTING_TILES) in both the kitchen and
# the bathroom Lighting modals. Dec 2026, round 2: the six lighting
# photos were living-room photos (wrong room), so they were removed —
# the tiles are label-only until the owner supplies real kitchen
# lighting shots. See docs/PHOTO-SOURCES.md section N and
# BATHROOM-SECTION.md.
USER_BATHROOM_OLD_PINK = "img/tools/user-bathroom-old-pink.webp"
USER_BATHROOM_RENOVATED_MARBLE = "img/tools/user-bathroom-renovated-marble.webp"
USER_BATHROOM_TILE_SWATCHES = "img/tools/user-bathroom-tile-swatches.webp"
USER_BATHROOM_STYLES_COLLAGE = "img/tools/user-bathroom-styles-collage.webp"
USER_BATHROOM_COMPACT_LAUNDRY = "img/tools/user-bathroom-compact-laundry.webp"
USER_BATHROOM_MODERN_SHOWER = "img/tools/user-bathroom-modern-shower.webp"
USER_BATHROOM_ELEMENT_BATHTUB = "img/tools/user-bathroom-element-bathtub.webp"
USER_BATHROOM_ELEMENT_SHOWER = "img/tools/user-bathroom-element-shower.webp"
USER_BATHROOM_ELEMENT_TOILET = "img/tools/user-bathroom-element-toilet.webp"
USER_BATHROOM_ELEMENT_SINK = "img/tools/user-bathroom-element-sink.webp"
USER_BATHROOM_ELEMENT_MIRROR = "img/tools/user-bathroom-element-mirror.webp"
USER_BATHROOM_ELEMENT_TOWEL_RACK = "img/tools/user-bathroom-element-towel-rack.webp"
# The 4 single bathrooms as example cards in the sections below the
# workbench ("More bathrooms to try"). Never before/after pairs.
USER_BATHROOM_EXAMPLES = (
    (USER_BATHROOM_TILE_SWATCHES, "Tile and finish swatches",
     "Tile and finish swatches — beige, tan, grey and blue mosaic tiles on white"),
    (USER_BATHROOM_STYLES_COLLAGE, "Four bathroom styles",
     "Four bathroom styles in one — dark slate shower, bright double vanity, white bathroom and plant-filled bathroom"),
    (USER_BATHROOM_COMPACT_LAUNDRY, "Compact laundry bathroom",
     "Compact bathroom with a glass shower, wall-hung toilet, washer-dryer and shelving"),
    (USER_BATHROOM_MODERN_SHOWER, "Modern white shower room",
     "Modern white shower room with a glass shower, digital controls and a vanity"),
)
# Bathroom Elements modal tiles (target screenshot, Dec 2026): one
# owner-supplied close-up per element, in the screenshot's tile order.
# Multi-pick: Confirm applies the comma-joined list, or "None" when
# nothing is picked (kitchen pattern).
USER_BATHROOM_ELEMENT_TILES = (
    {"label": "Bathtub", "image": USER_BATHROOM_ELEMENT_BATHTUB,
     "alt": "Freestanding bathtub by big windows with plants and a city view"},
    {"label": "Shower", "image": USER_BATHROOM_ELEMENT_SHOWER,
     "alt": "Walk-in shower with wood tile, a running rain head and a towel rail"},
    {"label": "Toilet", "image": USER_BATHROOM_ELEMENT_TOILET,
     "alt": "Wall-hung white toilet against grey tiles"},
    {"label": "Sink", "image": USER_BATHROOM_ELEMENT_SINK,
     "alt": "Rectangular vessel sink with a gold faucet, dark slate tiles and a candle"},
    {"label": "Mirror", "image": USER_BATHROOM_ELEMENT_MIRROR,
     "alt": "Double walnut vanity with two vessel sinks and a big backlit mirror"},
    {"label": "Towel Rack", "image": USER_BATHROOM_ELEMENT_TOWEL_RACK,
     "alt": "Heated towel rack with copper and brass rails, blue and green towels"},
)

# User-supplied photos (24 Dec 2026) — used ONLY on /use/ai-kitchen-design.
# 1-1f7e1e7e.webp/2-673d0279.webp are the same kitchen photographed
# twice — old dated oak, then the SAME kitchen renovated white: a true
# pair (the MAIN slider). 3-6 are single kitchens (example cards only).
# 7-12 are the same living room in six lightings — the Lighting picker
# modal thumbnails ONLY, never kitchen page images. The
# 1-50cdc14f..10-c870f954 batch is ten close-ups — the Kitchen Elements
# modal tiles ONLY. See docs/PHOTO-SOURCES.md section K and
# KITCHEN-SECTION.md.
USER_KITCHEN_OLD_OAK = "img/tools/user-kitchen-old-oak.webp"
USER_KITCHEN_RENOVATED_WHITE = "img/tools/user-kitchen-renovated-white.webp"
USER_KITCHEN_MODERN_ISLAND = "img/tools/user-kitchen-modern-island.webp"
USER_KITCHEN_WHITE_GREY = "img/tools/user-kitchen-white-grey.webp"
USER_KITCHEN_DARK = "img/tools/user-kitchen-dark.webp"
USER_KITCHEN_WHITE_GOLD = "img/tools/user-kitchen-white-gold.webp"
USER_KITCHEN_LIGHT_DAYLIGHT = "img/tools/user-kitchen-light-daylight.webp"
USER_KITCHEN_LIGHT_COOL_WHITE = "img/tools/user-kitchen-light-cool-white.webp"
USER_KITCHEN_LIGHT_EVENING = "img/tools/user-kitchen-light-evening.webp"
USER_KITCHEN_LIGHT_GOLDEN_HOUR = "img/tools/user-kitchen-light-golden-hour.webp"
USER_KITCHEN_LIGHT_SPOTLIGHT = "img/tools/user-kitchen-light-spotlight.webp"
USER_KITCHEN_LIGHT_COZY = "img/tools/user-kitchen-light-cozy.webp"
USER_KITCHEN_ELEMENT_CABINETRY = "img/tools/user-kitchen-element-cabinetry.webp"
USER_KITCHEN_ELEMENT_COUNTERTOP = "img/tools/user-kitchen-element-countertop.webp"
USER_KITCHEN_ELEMENT_ISLAND = "img/tools/user-kitchen-element-island.webp"
USER_KITCHEN_ELEMENT_SINK = "img/tools/user-kitchen-element-sink.webp"
USER_KITCHEN_ELEMENT_COOKTOP = "img/tools/user-kitchen-element-cooktop.webp"
USER_KITCHEN_ELEMENT_OVEN = "img/tools/user-kitchen-element-oven.webp"
USER_KITCHEN_ELEMENT_HOOD = "img/tools/user-kitchen-element-hood.webp"
USER_KITCHEN_ELEMENT_FRIDGE = "img/tools/user-kitchen-element-fridge.webp"
USER_KITCHEN_ELEMENT_DISHWASHER = "img/tools/user-kitchen-element-dishwasher.webp"
USER_KITCHEN_ELEMENT_PLANTS = "img/tools/user-kitchen-element-plants.webp"
# Lighting picker tiles (target screenshot, Dec 2026): the "None" tile has
# no image (a blank tile, like the screenshot). The subtitles are plain
# descriptions in our own words — the competitor's Kelvin numbers were
# not copied.
# Dec 2026, round 2 (owner rule, 13:54 IST): the six lighting photos were
# living-room photos — the wrong room for a kitchen Lighting modal — so
# they were removed. The tiles stay label-only until the owner supplies
# real kitchen lighting shots (one real kitchen under each lighting).
# Do NOT put the living-room photos back, do NOT reuse other photos, do
# NOT use the competitor's images. The same set is reused by the bathroom
# Lighting modal, which goes label-only too until real shots arrive.
# The alt texts below still describe the removed photos — rewrite them
# against the real shots when they arrive.
USER_KITCHEN_LIGHTING_TILES = (
    {"label": "None", "image": None, "subtitle": "Natural room lighting"},
    {"label": "Natural Daylight", "image": None,
     "alt": "Living room in soft natural daylight", "subtitle": "Soft sunlight"},
    {"label": "Cool White Office Light", "image": None,
     "alt": "Living room in cool white light", "subtitle": "Even and clear"},
    {"label": "Ambient Evening", "image": None,
     "alt": "Living room in warm evening light, lamps on", "subtitle": "Layered warm light"},
    {"label": "Golden Hour", "image": None,
     "alt": "Living room in warm golden sunlight", "subtitle": "Warm sunset"},
    {"label": "Directional Spotlight", "image": None,
     "alt": "Living room with a strong sunbeam shadow", "subtitle": "Dramatic focus"},
    {"label": "Warm Cozy Home", "image": None,
     "alt": "Living room in the evening with the table lamp and arc lamp on", "subtitle": "Soft layered glow"},
)
# Kitchen Elements modal tiles (target screenshot, Dec 2026): one
# close-up per element, in the screenshot's tile order.
USER_KITCHEN_ELEMENT_TILES = (
    {"label": "Cabinetry", "image": USER_KITCHEN_ELEMENT_CABINETRY,
     "alt": "Light wood kitchen cabinets with a marble backsplash"},
    {"label": "Countertop", "image": USER_KITCHEN_ELEMENT_COUNTERTOP,
     "alt": "Marble kitchen island countertop with a black faucet"},
    {"label": "Kitchen Island", "image": USER_KITCHEN_ELEMENT_ISLAND,
     "alt": "Kitchen island with a fluted wood front and three stools"},
    {"label": "Sink", "image": USER_KITCHEN_ELEMENT_SINK,
     "alt": "Copper kitchen sink with a gold faucet and herb pots"},
    {"label": "Cooktop", "image": USER_KITCHEN_ELEMENT_COOKTOP,
     "alt": "Gas cooktop with cast iron skillets"},
    {"label": "Oven", "image": USER_KITCHEN_ELEMENT_OVEN,
     "alt": "Built-in oven, lit, in wood cabinets"},
    {"label": "Range Hood", "image": USER_KITCHEN_ELEMENT_HOOD,
     "alt": "Stainless range hood over a dark tile backsplash"},
    {"label": "Refrigerator", "image": USER_KITCHEN_ELEMENT_FRIDGE,
     "alt": "Stainless side-by-side fridge in walnut cabinets"},
    {"label": "Dishwasher", "image": USER_KITCHEN_ELEMENT_DISHWASHER,
     "alt": "Open dishwasher, racks full of plates, bowls and glasses"},
    {"label": "Plants", "image": USER_KITCHEN_ELEMENT_PLANTS,
     "alt": "Green pothos plant in a pot on a kitchen windowsill"},
)
# The 4 single kitchens as example cards in the sections below the
# workbench ("More kitchen ideas to try"). Never before/after pairs.
USER_KITCHEN_EXAMPLES = (
    (USER_KITCHEN_MODERN_ISLAND, "Modern white kitchen",
     "Modern white kitchen with a marble island, black ovens and a big window"),
    (USER_KITCHEN_WHITE_GREY, "White and grey kitchen",
     "White and grey U-shaped kitchen with a stainless fridge and a gas range"),
    (USER_KITCHEN_DARK, "Dark charcoal kitchen",
     "Dark charcoal kitchen with a marble backsplash and a steel hood"),
    (USER_KITCHEN_WHITE_GOLD, "White kitchen, gold handles",
     "White kitchen with a marble island, gold handles and double ovens"),
)

# Tool switcher (Dec 2026 video flow): the competitor's workbench has a
# dropdown at the top of the left panel listing all its tools ("Popular
# Tools"). Ours lists the site's 11 interior sections + Window Design, in
# the same order on every page; the template marks the current page
# selected and tools-v1.js navigates on change. One list, shared by all
# pages in this file — do not keep per-page partial lists.
TOOL_SWITCHER_ALL = [
    ("AI Interior Design", "/features/interior-design"),
    ("AI Cabinet Design", "/features/tools/cabinet-design"),
    ("AI Room Cleaner", "/features/declutter-empty-room"),
    ("Furniture Replacement", "/features/tools/furniture-replacement"),
    ("Furniture Generator", "/features/tools/furniture-generator"),
    ("Furniture Visualizer", "/features/tools/furniture-visualizer"),
    ("Paint Color Visualizer", "/features/material-color-swap"),
    ("Kitchen Design", "/use/ai-kitchen-design"),
    ("Living Room Design", "/features/tools/living-room-design"),
    ("Bedroom Design", "/use/ai-bedroom-design"),
    ("Bathroom Design", "/use/ai-bathroom-design"),
    ("Window Design", "/features/tools/window-design"),
]


WORKBENCH = {
    "/features/interior-design": {
        "hero_title": "Transform your space with AI interior design",
        "hero_lead": (
            "Upload a photo of your room, choose the room type and the style "
            "you like, and see how the room could look furnished. Start from "
            "an empty room or restyle the one you already have."
        ),
        "hero_image": USER_INTERIOR_AFTER,
        "hero_alt": (
            "The same living room furnished in mid-century modern with tan "
            "leather sofas, a teal armchair and a sputnik chandelier"
        ),
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your room",
        "tool_switcher": TOOL_SWITCHER_ALL,
        "result_pill": "AI-Generated Result",
        "floor_plan_link": {"href": "/floor-plan-generator", "label": "Try Floor Plan Rendering"},
        "tabs": [("design", "Design", "Transform your space"), ("edit", "Edit", "Make specific changes")],
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        # Design tab, in the competitor's order (home-design.ai, captured
        # 2026-12-26): Design Mode pills, Room Type modal, Design Style
        # modal, then More Settings — Color Tone, Furniture Preference,
        # Material Preference, Elements, Lighting, Keep Existing Furniture
        # toggle, Additional Information box. The Edit tab carries the
        # source-image strip, the furniture-images upload, quick-change
        # chips, Enhance Prompt and the Describe box (prompt_tab="edit").
        "prompt_tab": "edit",
        "prompt_field": {
            "label": "Describe Your Replacement",
            "hint": "",
            "placeholder": "e.g. Replace the existing sofa with a modern white sofa, modern style.",
        },
        "edit_upload": {
            "label": "Upload an image",
            "hint": "JPG, PNG or WebP.",
        },
        "furniture_upload": {
            "label": "Upload furniture images",
            "hint": "Upload up to 6 furniture images.",
        },
        "groups": [
            {"id": "design-mode", "label": "Design Mode", "tab": "design",
             "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "room-type", "label": "Room Type", "tab": "design",
             "default": "Living Room",
             "options": [t["label"] for t in ROOM_TYPE_TILES],
             "modal": {"id": "room-type-modal", "title": "Choose Room Type",
                       "pick": "option", "button_label": "Choose",
                       "tiles": list(ROOM_TYPE_TILES)}},
            {"id": "design-style", "label": "Design Style", "tab": "design",
             "default": "Modern",
             "options": [label for _, label in USER_STYLE_TILES],
             "modal": {"id": "design-style-modal", "title": "Choose Design Style",
                       "pick": "option", "button_label": "Choose",
                       "tiles": list(USER_STYLE_MODAL_TILES)}},
            {"id": "color-tone", "label": "Color Tone", "tab": "design",
             "options": ["Follow Style", "High Saturation Vibrant",
                         "Low Saturation Soft", "Neutral Black White Gray",
                         "Morandi"],
             "default": "Follow Style"},
            {"id": "furniture-preference", "label": "Furniture Preference",
             "tab": "design",
             "options": ["Follow Style", "Avant-Garde Sculptural Furniture",
                         "Simple Clean Basic Furniture"],
             "default": "Follow Style"},
            {"id": "material-preference", "label": "Material Preference",
             "tab": "design",
             "options": ["Follow Style", "Fabric", "Wood", "Marble", "Glass",
                         "Metal", "Wall Paint", "Wallpaper", "Rug", "Plants"],
             "default": "Follow Style"},
            {"id": "elements", "label": "Elements", "tab": "design",
             "default": "None",
             "options": ["None", "Shelving", "Coffee Table", "Rug", "Armchair",
                         "Plants", "Sofa", "Curtains", "Floor Lamp",
                         "Side Table"],
             "modal": {"id": "interior-elements-modal",
                       "title": "Choose Elements", "pick": "element",
                       "button_label": "Choose",
                       "tiles": list(INTERIOR_ELEMENT_TILES)}},
            {"id": "lighting", "label": "Lighting", "tab": "design",
             "default": "None",
             "options": ["None", "Natural Daylight", "Cool White Office Light",
                         "Ambient Evening", "Golden Hour",
                         "Directional Spotlight", "Warm Cozy Home"],
             "modal": {"id": "interior-lighting-modal",
                       "title": "Choose Lighting", "pick": "option",
                       "button_label": "Choose",
                       "tiles": list(USER_KITCHEN_LIGHTING_TILES)}},
            # Edit-tab chips + Enhance (cabinet pattern): local composition
            # from the panel's own picks — no AI enhance service exists.
            {"id": "edit-chips", "kind": "chips", "label": "Quick changes",
             "tab": "edit",
             "options": ["Replace the sofa", "Add a floor lamp",
                         "Change the wall colour", "Restyle the whole room"],
             "enhance_template": "Room: {room}, Style: {style}, Design mode: {mode}"},
        ],
        "toggles": [
            {"id": "keep-furniture", "label": "Keep Existing Furniture",
             "default": False,
             "prompt_text": "Keep the existing furniture in the redesign."},
        ],
        "notes": {
            "label": "Additional Information",
            "hint": "",
            "placeholder": "e.g. Keep the existing floor and the large window, add a reading corner.",
        },
        "selects": [
            {"id": "count", "label": "Number of Images",
             "options": ["1", "2", "3", "4"], "shared": True},
            {"id": "model", "label": "Model", "options": ["Basic"], "shared": True},
        ],
        "example_images": [
            (USER_INTERIOR_BEFORE, "Empty living room", "Empty living room"),
            ("img/tools/interior-empty-bedroom-set.jpg", "Empty bedroom, ready to furnish", "Empty bedroom"),
            ("img/tools/interior-kitchen-white-cupboards.jpg", "Spacious kitchen with white cupboards", "White-cupboard kitchen"),
            ("img/tools/interior-bedroom-beige.jpg", "Modern bedroom in warm beige", "Beige bedroom"),
            ("img/tools/interior-bathroom-marble.jpg", "Bathroom with marble walls and shelves", "Marble bathroom"),
            ("img/tools/interior-living-room-plants.jpg", "Living room with a sofa and plants", "Living room with plants"),
        ],
        "prompt_template": (
            "Redesign this {room} in {style} style ({mode}). Colour tone: "
            "{color-tone}. Furniture: {furniture-preference}. Materials: "
            "{material-preference}. Lighting: {lighting}. Elements to include: "
            "{elements}. Keep the existing windows, doors and room dimensions. "
            "Furnish it to fit the space."
        ),
        "photo_preset": ("interiors", "Interior style transfer"),
        "slider": {
            "before": USER_INTERIOR_BEFORE,
            "after": USER_INTERIOR_AFTER,
            "before_alt": "Empty living room with beige walls and a wood floor, before furnishing",
            "after_alt": "The same living room furnished in mid-century modern with tan leather sofas, a teal armchair and a sputnik chandelier",
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the interior tool does",
            "eyebrow": "AI INTERIOR DESIGN",
            "headline": "Restyle your whole <span class=\"cap-red\">room</span> in seconds",
            "items": [
                ("Reads your room first",
                 "It looks at the shape of the room, the light and what is already fixed — doors, windows, built-in storage — before suggesting anything."),
                ("Matches a style to you",
                 "Pick a style and the tool keeps the palette, materials and furniture in that direction instead of mixing everything at once."),
                ("Shows a result in seconds",
                 "You get a furnished concept to compare against your photo, so you can decide what to buy or change before spending anything."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real interior photo per row (Dec 2026, alternating
            # image+text rows): row 1 the room-scan overlay — the reading
            # itself; row 2 the plant-filled living room — one palette,
            # textiles and furnishings in a single direction; row 3 the
            # white-cupboard kitchen — a furnished result to compare
            # against the photo. NO row image is the page hero or a
            # main-slider image: the furnished mid-century room was both,
            # so row 2 was swapped (26 Dec 2026), and the soft-cream room
            # was swapped too — it is near-square (1.00) and dominated the
            # section, while the other rows are wide. Rows 2 and 3 also
            # appear as small example tiles below the workbench — flagged
            # in the batch report. Full image, natural aspect.
            "images": [
                (USER_ROOM_SCAN,
                 "Living room with a room-scan overlay showing measurements, light levels and furniture dimensions",
                 ""),
                ("img/tools/interior-living-room-plants.jpg",
                 "Living room with a sofa and plants",
                 ""),
                ("img/tools/interior-kitchen-white-cupboards.jpg",
                 "Spacious kitchen with white cupboards",
                 ""),
            ],
            "bullets": [
                ["the shape of the room, the light",
                 "Doors, windows, built-in storage",
                 "Before suggesting anything"],
                ["Pick a style",
                 "The palette, materials and furniture in that direction",
                 "Instead of mixing everything at once"],
                ["A furnished concept to compare against your photo",
                 "Decide what to buy or change",
                 "Before spending anything"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        "why": {
            "title": "Why design your room here",
            "items": [
                ("Free, no account",
                 "Try a room without signing up or paying. The tool panel above works on the example photos right now."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Every room, not just living rooms",
                 "Kitchen, bedroom, bathroom, office, dining room and more — pick the room type and the layout follows it."),
                ("Keep what you like",
                 "The Edit tab lets you name what to preserve — the sofa, the floor, the wall openings — and change only the rest."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the starting photo next to the concept, so a bad idea is obvious before you commit."),
                ("Part of the whole house",
                 "When the room works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Choose the room type and style",
                 "Pick from 12 room types and 18 styles, then set the design mode — redesign, furniture placement, empty room or festive decor."),
                ("Generate and download",
                 "Press Generate to see the concept for your photo, then take the brief to the designer or download the concept."),
            ],
        },
        "styles": {
            "title": "Living-room styles to try",
            "tiles": list(USER_STYLE_TILES),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Try kitchen cabinets, bathroom vanities and wardrobes in your own room.",
                 "img/tools/interior-kitchen-navy-lower.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Clear the furniture out of a room photo and see the empty space first.",
                 "img/tools/interior-living-room-festive.jpg", "/features/declutter-empty-room"),
                ("AI Virtual Tour",
                 "Turn a room photo into a short walkthrough video with camera motion.",
                 "img/collections/3d-house-design.webp", "/features/image-to-video"),
            ],
        },
        "faq": [
            ("Is the AI interior design tool free?",
             "Yes. The tool panel on this page is free to try on the example photos, and there is no login. The live photo redesign on the site is also free."),
            ("Do I need to sign up?",
             "No. There is no account on this site. Your photo is only used to make your design."),
            ("What makes a good room photo?",
             "Daylight, taken from a corner so two walls are visible, with the whole room in frame. Avoid photos taken at night or with a strong flash, and keep the camera level."),
            ("Will the result match my room exactly?",
             "No — it is a concept, not a measured drawing. Fixtures can move and apparent sizes can change. Check every idea against your real room and its measurements before buying furniture."),
            ("Can I use the result for my whole house?",
             "Yes. Take the room brief into the AI House Designer and the 3D builder, where the same style can be carried through the floor plan and the other rooms."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to redesign your room?",
            "body": "Upload a photo, pick a style, and see the concept — free, no login.",
            "button": "Try Interior Design now",
        },
        "studio_link": None,
    },
    "/features/tools/room-design-concept": {
        "hero_title": "Room design concept — start from an idea, not a photo",
        "hero_lead": (
            "Describe the room you want and get a design concept with "
            "practical circulation, storage and layered lighting — free, "
            "with no login. Then take the concept into the interior designer "
            "with your own room photo."
        ),
        "hero_image": "img/tools/interior-empty-living-room.jpg",
        "hero_alt": "Bright empty modern room with white walls, dark wood floor and a large black-framed window",
        "hero_section_image": "img/tools/interior-living-room-white-couch.jpg",
        "hero_section_alt": "Living room with a white sofa",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your room concept",
        "tool_switcher": TOOL_SWITCHER_ALL,
        "tabs": None,
        "upload": {
            "label": "Upload a room photo (optional)",
            "hint": "JPG, PNG or WebP.",
        },
        "groups": [
            {"id": "design-mode", "label": "Design mode", "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
            {"id": "ratio", "label": "Image ratio", "shared": True,
             # Auto first: the competitor's ratio picker shows Auto
             # selected. Same 10-option set as cabinet-design, so the
             # combined ratio+count button renders here too.
             "options": ["Auto", "16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "9:21", "2:3", "3:2"]},
        ],
        "modal": {
            "id": "room-type-modal",
            "title": "Choose a room type",
            "button_label": "Choose a room type",
            "output_label": "Room type",
            "options": list(ROOM_TYPE_TILES),
        },
        "example_images": None,
        "prompt_template": (
            "Create an interior design concept for a {room} in {style} style "
            "({mode}). Practical circulation, storage and layered lighting."
        ),
        "photo_preset": ("interiors", "Room design concept"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What a room concept gives you",
            "eyebrow": "ROOM DESIGN CONCEPT",
            "headline": "Start from an <span class=\"cap-red\">idea</span>, not a photo",
            "items": [
                ("A layout before the shopping",
                 "See where the seating, storage and walkways go, so furniture is bought to fit the room, not the other way round."),
                ("A style direction to follow",
                 "One palette, one set of materials and one style, so the room reads as a whole instead of a collection of buys."),
                ("A brief you can hand over",
                 "The concept, the room type and the style become the brief for the interior designer, the cabinet tool or a professional."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the white-sofa open-plan room —
            # seating, storage and walkways in view; row 2 the elegant
            # grey-sofa room — one palette, one set of materials, one
            # style. NO row image is the page hero: the empty living
            # room is the hero. Row 3 has NO image: the only other
            # images in this entry are portrait (0.67) kitchen and
            # living-room photos, so no distinct fitting wide image
            # exists for it — the row renders text-only and this is
            # reported honestly. Both row images also appear elsewhere
            # on the page (row 1 is the hero-section image, row 2 an
            # explore card) — flagged in the batch report. Full image,
            # natural aspect.
            "images": [
                ("img/tools/interior-living-room-white-couch.jpg",
                 "Living room with a white sofa",
                 ""),
                ("img/tools/interior-living-room-neutral.jpg",
                 "Elegant living room with a grey sofa, chandelier and tall windows",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["See where the seating, storage and walkways go",
                 "so furniture is bought to fit the room",
                 "not the other way round"],
                ["One palette, one set of materials and one style",
                 "so the room reads as a whole",
                 "instead of a collection of buys"],
                ["The concept, the room type and the style",
                 "become the brief",
                 "for the interior designer, the cabinet tool or a professional"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        "why": {
            "title": "Why start with a concept",
            "items": [
                ("Free, no account",
                 "Try a concept without signing up or paying. The panel above works on the example photos right now."),
                ("Decide before you spend",
                 "A concept costs nothing; the wrong sofa does not. Compare the idea against your room first."),
                ("Every room type",
                 "Living room, kitchen, bedroom, bathroom, office and more — pick the room and the layout follows it."),
                ("Keeps circulation in mind",
                 "The concept is built around how people move through the room, not only how it photographs."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so the change is easy to judge."),
                ("Part of the whole house",
                 "When the concept works, open the same brief in the AI House Designer and carry the style through the plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Pick the room type and style",
                 "Choose from 12 room types and 8 styles, then set the design mode for the concept you want."),
                ("Add your photo, or use an example",
                 "Upload your own room photo, or start from an example image to see how the panel works."),
                ("Generate and take it further",
                 "Press Generate to see the concept, then open it in the interior designer with your own photo."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Furnish your own room photo in the style from your concept.",
                 "img/tools/interior-living-room-neutral.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage that your concept calls for.",
                 "img/tools/interior-kitchen-charcoal-oak.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then build the concept on a clean slate.",
                 "img/tools/interior-living-room-chandelier.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the room design concept tool free?",
             "Yes. The panel on this page is free to try, and there is no login."),
            ("Do I need a photo to get a concept?",
             "No. You can start from the room type and style alone. Adding your own photo makes the concept match your room's shape and light."),
            ("What is the difference from AI Interior Design?",
             "This page builds the idea — room type, style and layout direction. AI Interior Design applies that idea to a photo of your own room."),
            ("Will the concept fit my room?",
             "It is a concept, not a measured drawing. Check door swings, walkways and furniture sizes against your real measurements before buying anything."),
            ("Can I change the style later?",
             "Yes. Pick another style in the panel and generate again — the room type and layout direction stay, the palette and furniture change."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see your room as a concept?",
            "body": "Pick a room type and a style, and see the idea — free, no login.",
            "button": "Try a Room Concept now",
        },
        "studio_link": None,
    },
    "/use/ai-kitchen-design": {
        "hero_title": "See your ideal kitchen before you renovate",
        "hero_lead": (
            "Upload a photo of your kitchen, pick the cabinets, worktops "
            "and lighting, and preview the remodelled kitchen side by side "
            "with the original — free, no login."
        ),
        "hero_image": USER_KITCHEN_RENOVATED_WHITE,
        "hero_alt": "Renovated white kitchen with shaker cabinets, white subway tile and a brass hood",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your kitchen",
        "tabs": None,
        "tool_switcher": TOOL_SWITCHER_ALL,
        "upload": {
            "label": "Upload a kitchen photo",
            "hint": "JPG, PNG or WebP.",
        },
        "groups": [
            {"id": "kitchen-style", "label": "Kitchen style", "options": ["Modern", "Traditional", "Minimalist", "Scandinavian", "Mid-Century", "Industrial"], "default": "Modern"},
            {"id": "cabinet-finish", "label": "Cabinet Finish", "section": "Material", "options": ["Original", "Wood", "Glossy Lacquer", "Matte Lacquer", "Laminate", "Brushed Metal", "Glass Front"], "default": "Original"},
            {"id": "countertop", "label": "Countertop", "options": ["Original", "Marble", "Quartz", "Sintered Slab", "Granite", "Butcher Block", "Stainless Steel", "Terrazzo", "Concrete"], "default": "Original"},
            {"id": "backsplash", "label": "Backsplash", "options": ["Original", "Subway Tile", "Mosaic", "Marble Slab", "Fish-scale Tile", "Patterned Tile", "Metal Tile"], "default": "Original"},
            {"id": "flooring", "label": "Flooring", "options": ["Original", "Hardwood", "Wood-look Tile", "Terrazzo", "Natural Stone", "Microcement"], "default": "Original"},
            # Lighting and Kitchen Elements are picked in modals (target
            # screenshots, Dec 2026) — see the "modal" key and the
            # picker-modals block in templates/site_section.html. They
            # are still groups, so the server resolves {lighting} and
            # {elements} from their defaults and the prompt never shows
            # a literal. Lighting is a single pick; elements is
            # multi-pick (Confirm applies the comma-joined list, or
            # "None" when nothing is picked).
            {"id": "lighting", "label": "Lighting", "options": ["None", "Natural Daylight", "Cool White Office Light", "Ambient Evening", "Golden Hour", "Directional Spotlight", "Warm Cozy Home"], "default": "None", "modal": {"id": "kitchen-lighting-modal", "title": "Lighting", "tiles": USER_KITCHEN_LIGHTING_TILES, "pick": "option", "button_label": "Choose"}},
            {"id": "elements", "label": "Kitchen Elements", "options": ["None", "Cabinetry", "Countertop", "Kitchen Island", "Sink", "Cooktop", "Oven", "Range Hood", "Refrigerator", "Dishwasher", "Plants"], "default": "None", "modal": {"id": "kitchen-elements-modal", "title": "Kitchen Elements", "tiles": USER_KITCHEN_ELEMENT_TILES, "pick": "element", "button_label": "Choose"}},
        ],
        "notes": {
            "label": "Additional Information",
            "hint": "(Optional)",
            "placeholder": "e.g. Add more cabinet storage, switch to modern appliances, use bright countertops, optimize the work triangle layout...",
        },
        "selects": [
            # The tool has one model only, Basic, free. No higher tier
            # exists on this site (same as the other owner sections).
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # Owner-supplied true pair (24 Dec 2026), offered first in
            # the modal: the SAME kitchen photographed twice — old dated
            # oak, then renovated white. Direction is old -> renovated:
            # this tool remodels a kitchen.
            (USER_KITCHEN_OLD_OAK, "Old dated oak kitchen with a beige tile backsplash and a patterned floor", "Old oak kitchen"),
            (USER_KITCHEN_RENOVATED_WHITE, "The same kitchen renovated — white shaker cabinets, white subway tile, gold faucet and a brass hood", "Renovated white kitchen"),
        ],
        "prompt_template": (
            "Redesign this kitchen in {kitchen-style} style. Cabinet "
            "finish: {cabinet-finish}; countertop: {countertop}; "
            "backsplash: {backsplash}; flooring: {flooring}. Lighting: "
            "{lighting}. Kitchen elements to include: {elements}. Keep "
            "the existing plumbing, window and door positions. Improve "
            "circulation, storage and task lighting."
        ),
        "photo_preset": ("interiors", "Kitchen design"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME kitchen photographed twice — old dated oak, then
            # renovated white with shaker cabinets, white subway tile,
            # a gold faucet and a brass hood. Direction is old ->
            # renovated: this tool remodels a kitchen. This is the
            # centrepiece in the preview box.
            "before": USER_KITCHEN_OLD_OAK,
            "after": USER_KITCHEN_RENOVATED_WHITE,
            "before_alt": "Old dated oak kitchen with a beige tile backsplash and a patterned floor",
            "after_alt": "The same kitchen renovated — white shaker cabinets, white subway tile, gold faucet and a brass hood",
            "wood_tint": False,
        },
        # No extra_sliders: exactly one true pair exists for this
        # section. The 4 single kitchens are NOT pairs — they go in
        # the "styles" gallery below, never in a slider.
        # Result pill (target screenshot): "AI-Generated Result" above
        # the preview slider. Gold, as in the screenshot — the one
        # accent the target keeps; the Generate button stays green.
        "result_pill": "AI-Generated Result",
        "media": None,
        "styles": {
            "title": "More kitchen ideas to try",
            "tiles": list(USER_KITCHEN_EXAMPLES),
        },
        "capabilities": {
            "title": "What the kitchen tool does",
            "eyebrow": "AI KITCHEN DESIGN",
            "headline": "See your ideal <span class=\"cap-red\">kitchen</span> before you renovate",
            "items": [
                ("Compares layouts on your photo",
                 "A straight run, an L-shape or an island — judged against your actual walls, window and door, not a generic plan."),
                ("Tests cabinet fronts and finishes",
                 "Compare colours and materials on the same kitchen before ordering anything from a showroom or carpenter."),
                ("Keeps the working triangle in view",
                 "Sink, hob and fridge stay within easy reach, with clear space to open drawers and the dishwasher."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real kitchen photo per row (Dec 2026, alternating
            # image+text rows): row 1 the white kitchen with a marble
            # island and gold handles — the island layout, judged against
            # the room's actual walls and window; row 2 the light-wood
            # cabinetry close-up — the cabinet fronts and finish themselves;
            # row 3 the white-and-grey U-shaped kitchen — sink, gas range,
            # fridge and dishwasher all in one frame, the working triangle.
            # NO row image is the page hero or a main-slider image: the
            # old-oak / renovated-white pair is the slider. All three rows
            # also appear as small tiles elsewhere on the page (rows 1 and
            # 3 in the gallery, row 2 in the Kitchen Elements modal) —
            # flagged in the batch report. Full image, natural aspect.
            "images": [
                (USER_KITCHEN_WHITE_GOLD,
                 "White kitchen with a marble island, gold handles and double ovens",
                 ""),
                (USER_KITCHEN_ELEMENT_CABINETRY,
                 "Light wood kitchen cabinets with a marble backsplash",
                 ""),
                (USER_KITCHEN_WHITE_GREY,
                 "White and grey U-shaped kitchen with a stainless fridge and a gas range",
                 ""),
            ],
            "bullets": [
                ["A straight run, an L-shape or an island",
                 "judged against your actual walls, window and door",
                 "not a generic plan"],
                ["Compare colours and materials on the same kitchen",
                 "before ordering anything",
                 "from a showroom or carpenter"],
                ["Sink, hob and fridge stay within easy reach",
                 "with clear space to open drawers",
                 "and the dishwasher"],
            ],
            "icons": ["scan", "palette", "storage"],
        },
        "why": {
            "title": "Why plan your kitchen here",
            "items": [
                ("Free, no account",
                 "Try kitchen ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure before you order",
                 "The concept is a starting point — always check the real wall length, door swing and appliance sizes before ordering."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same kitchen before and after renovation, so a change is easy to judge."),
                ("Cabinets and room, together",
                 "When the layout works, open the cabinet designer and plan the storage on the same brief."),
                ("Part of the whole house",
                 "Take the kitchen brief into the AI House Designer and see it against the dining area and the floor plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your kitchen photo",
                 "Photograph it from a corner in daylight, with the whole run of cabinets in frame. Or choose an example image to try the panel."),
                ("Choose the materials and lighting",
                 "Pick a cabinet finish, countertop, backsplash and flooring, then a lighting mood and the elements to focus on — and add anything else in the Additional Information box."),
                ("Generate and check the measurements",
                 "Press Generate to see the concept, then measure the real wall and check every idea against it."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Plan the kitchen cabinets, drawers and finishes in detail.",
                 "img/tools/interior-kitchen-black-white-island.jpg", "/features/tools/cabinet-design"),
                ("AI Interior Design",
                 "Redesign the adjoining dining or living area in the same style.",
                 "img/tools/interior-living-room-kitchen-zone.jpg", "/features/interior-design"),
                ("AI Room Cleaner",
                 "Empty the kitchen first, then plan the layout on a clean slate.",
                 "img/tools/interior-dining-room-wooden-set.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI kitchen design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the kitchen fit my wall?",
             "The concept does not measure your wall. Measure the length, height, door swings and the position of the sink, hob and sockets, and check the concept against those numbers before ordering."),
            ("Can I keep my existing plumbing?",
             "Say so in the panel: name the sink, hob and window as fixed, and the concept keeps them where they are. Moving plumbing is a separate job with its own cost."),
            ("What photo works best?",
             "A corner photo in daylight, with the whole cabinet run and the floor visible. Avoid wide-angle distortion and photos taken at an angle."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
            ("What are the Lighting and Kitchen Elements pickers?",
             "Lighting sets the mood of the concept — pick a daylight or evening look from the Lighting picker. Kitchen Elements names the parts to focus on — cabinets, island, sink and the rest — so the concept spends its effort where you care most. Pick one lighting and as many elements as you like, then press Confirm."),
        ],
        "cta": {
            "title": "Ready to see your kitchen redesigned?",
            "body": "Upload a photo, pick a style, and compare the layout — free, no login.",
            "button": "Try Kitchen Design now",
        },
        "studio_link": None,
    },
    "/use/ai-bathroom-design": {
        # Owner-supplied photos (24 Dec 2026), 12 images: one true
        # pair + 4 scroll-up singles + 6 Bathroom Elements tiles.
        # Target: the competitor's Bathroom Design workbench screenshots
        # (image-1ab6b881.png main, image-16b05755.png Lighting modal,
        # image-652eb666.png Bathroom Elements modal): left panel with
        # tool dropdown, upload box, floor-plan link, Design Style
        # dropdown, Lighting and Bathroom Elements picker rows, Keep
        # Existing Furniture toggle and Additional Information box;
        # right Preview/History tabs, gold result pill, big before/after
        # slider. Matched in green/white/black — the competitor's red
        # Generate and Confirm stay green here.
        # Own headline (not the competitor's): same promise, our own words.
        "hero_title": "See your dream bathroom before you renovate",
        "hero_lead": (
            "Upload a photo of your bathroom, pick a style, and preview "
            "a functional layout with fixtures, tiles and storage to match "
            "— free, no login."
        ),
        "hero_image": USER_BATHROOM_RENOVATED_MARBLE,
        "hero_alt": "The same bathroom renovated — white marble, glass shower, freestanding tub and wood vanity",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your bathroom",
        "tabs": None,
        # Tool switcher (target screenshot): a dropdown at the top of the
        # panel listing the site's bathroom/interior tools; picking one
        # navigates to that tool's page (tools-v1.js [data-tool-switcher]).
        "tool_switcher": TOOL_SWITCHER_ALL,
        "upload": {
            "label": "Upload your bathroom image",
            # The screenshot promises "Images and PDF • Max 50MB", but
            # the form only accepts JPG/PNG/WebP images, so the hint
            # keeps the honest wording used on the other owner pages.
            "hint": "Click to upload or drag and drop. JPG, PNG or WebP.",
        },
        # Floor-plan link (target screenshot): "Have a floor plan? Try
        # Floor Plan Rendering" under the upload box. It points at the
        # site's real floor plan generator — the template renders it
        # only when a page sets workbench.floor_plan_link.
        "floor_plan_link": {"href": "/floor-plan-generator", "label": "Try Floor Plan Rendering"},
        "groups": [
            # Design Style (target screenshot): a style picker, shown
            # as a dropdown on the competitor's page. This site renders
            # style groups as pill rows (same as the interior, kitchen
            # and bedroom pages) — the options and the default match the
            # screenshot: Scandinavian is the selected style there.
            # The prompt resolves {style} from this group id
            # (app.py alias map), so it must stay a group, not a select.
            {"id": "design-style", "label": "Design Style", "options": list(STYLES), "default": "Scandinavian"},
            # Lighting and Bathroom Elements are picked in modals (target
            # screenshots, Dec 2026) — see the "modal" key and the
            # picker-modals block in templates/site_section.html. They
            # are still groups, so the server resolves {lighting} and
            # {elements} from their defaults and the prompt never shows
            # a literal. Lighting is a single pick; elements is
            # multi-pick (Confirm applies the comma-joined list, or
            # "None" when nothing is picked).
            # Lighting reuses the kitchen's lighting tiles
            # (USER_KITCHEN_LIGHTING_TILES) in both the kitchen and the
            # bathroom Lighting modals — label-only since Dec 2026, round
            # 2, when the living-room photos were removed; real kitchen
            # lighting shots are awaited from the owner.
            {"id": "lighting", "label": "Lighting", "options": ["None", "Natural Daylight", "Cool White Office Light", "Ambient Evening", "Golden Hour", "Directional Spotlight", "Warm Cozy Home"], "default": "None", "modal": {"id": "bathroom-lighting-modal", "title": "Lighting", "tiles": USER_KITCHEN_LIGHTING_TILES, "pick": "option", "button_label": "Choose"}},
            {"id": "elements", "label": "Bathroom Elements", "options": ["None", "Bathtub", "Shower", "Toilet", "Sink", "Mirror", "Towel Rack"], "default": "None", "modal": {"id": "bathroom-elements-modal", "title": "Bathroom Elements", "tiles": USER_BATHROOM_ELEMENT_TILES, "pick": "element", "button_label": "Choose"}},
        ],
        # Keep Existing Furniture toggle (target screenshot): off by
        # default. When on, tools-v1.js appends the toggle text to the
        # composed prompt ([data-prompt-toggle]) — it is not a prompt
        # placeholder, so nothing literal can show. The toggle is a new
        # shared control (templates/site_section.html workbench.toggles).
        "toggles": [
            {"id": "keep-furniture", "label": "Keep Existing Furniture",
             "hint": "Preserve current furniture in your redesign",
             "prompt_text": "Keep the existing furniture in the redesign.",
             "default": False},
        ],
        # Additional Information (target screenshot): the free-text box
        # under the toggle. The template's "notes" box (kitchen
        # pattern) appends the text to the composed prompt via
        # tools-v1.js ([data-prompt-notes]) — it is not a prompt
        # placeholder, so nothing literal can show.
        "notes": {
            "label": "Additional Information",
            "hint": "(Optional)",
            "placeholder": "e.g. Add more storage space, switch to modern fixtures, use brighter tiles, rethink the vanity layout...",
        },
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            # The screenshot's "Fast & efficient" model note has no slot in
            # the shared select markup, so it is not rendered.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # The one true pair on this page: the SAME bathroom
            # photographed twice — empty old bathroom, then renovated. The
            # modal offers the pair first.
            (USER_BATHROOM_OLD_PINK, "Empty old bathroom with pink and cream checkerboard tiles, a bare bulb and exposed pipes", "Empty old bathroom"),
            (USER_BATHROOM_RENOVATED_MARBLE, "The same bathroom renovated — white marble, glass shower, freestanding tub and wood vanity", "Renovated bathroom"),
        ],
        "prompt_template": (
            "Redesign this bathroom in {style} style for a calm, "
            "easy-to-clean room. Lighting: {lighting}. Bathroom elements "
            "to include: {elements}. Keep the existing plumbing, window "
            "and door swing. Improve circulation, storage and task lighting."
        ),
        "photo_preset": ("interiors", "Bathroom design"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME bathroom photographed twice — old empty bathroom
            # (pink and cream checkerboard tiles, bare bulb, exposed
            # pipes, dirty floor), then renovated (white marble, glass
            # shower, freestanding tub, wood vanity). Direction is old
            # -> renovated: this tool remodels a bathroom. This is the
            # centrepiece in the preview box, and it is the exact pair
            # in the target screenshot's main before/after.
            "before": USER_BATHROOM_OLD_PINK,
            "after": USER_BATHROOM_RENOVATED_MARBLE,
            "before_alt": "Empty old bathroom with pink and cream checkerboard tiles, a bare bulb and exposed pipes",
            "after_alt": "The same bathroom renovated — white marble, glass shower, freestanding tub and wood vanity",
            "wood_tint": False,
        },
        # Result pill (target screenshot): "AI-Generated Result" above
        # the preview slider. Gold, as in the screenshot — the one
        # accent the target keeps; the Generate button stays green.
        "result_pill": "AI-Generated Result",
        "media": None,
        "capabilities": {
            "title": "What the bathroom tool does",
            "eyebrow": "AI BATHROOM DESIGN",
            "headline": "See your dream <span class=\"cap-red\">bathroom</span> before you renovate",
            "items": [
                ("Plans around the plumbing",
                 "Shower, basin and WC are placed against the real walls and door swing in your photo, not a generic plan."),
                ("Compares vanities and finishes",
                 "One basin or two, with drawers that actually close — and tile, paint and timber finishes compared on the same room."),
                ("Keeps the small room usable",
                 "Clear floor space, reachable storage and a door that opens fully matter more in a bathroom than in any other room."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real bathroom photo per row (Dec 2026, alternating
            # image+text rows): row 1 the walk-in shower close-up — the
            # shower placed against the room's real walls; row 2 the double
            # walnut vanity with two vessel sinks — one basin or two, with
            # drawers that close; row 3 the compact laundry bathroom —
            # clear floor, reachable shelving and a wall-hung WC in a small
            # room. NO row image is the page hero or a main-slider image:
            # the old-pink / renovated-marble pair is the slider. All three
            # rows also appear as small tiles elsewhere on the page (rows 1
            # and 2 in the Bathroom Elements modal, row 3 in the gallery) —
            # flagged in the batch report. Row 3 carries a faint sparkle
            # watermark ghost bottom-right (cleaning remnant) — flagged.
            # Full image, natural aspect.
            "images": [
                (USER_BATHROOM_ELEMENT_SHOWER,
                 "Walk-in shower with wood tile, a running rain head and a towel rail",
                 ""),
                (USER_BATHROOM_ELEMENT_MIRROR,
                 "Double walnut vanity with two vessel sinks and a big backlit mirror",
                 ""),
                (USER_BATHROOM_COMPACT_LAUNDRY,
                 "Compact bathroom with a glass shower, wall-hung toilet, washer-dryer and shelving",
                 ""),
            ],
            "bullets": [
                ["Shower, basin and WC",
                 "placed against the real walls and door swing in your photo",
                 "not a generic plan"],
                ["One basin or two",
                 "with drawers that actually close",
                 "tile, paint and timber finishes compared on the same room"],
                ["Clear floor space, reachable storage",
                 "and a door that opens fully",
                 "matter more in a bathroom than in any other room"],
            ],
            "icons": ["scan", "palette", "storage"],
        },
        "why": {
            "title": "Why plan your bathroom here",
            "items": [
                ("Free, no account",
                 "Try bathroom ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure before you order",
                 "The concept is a starting point — always check the real wall lengths, door swing and pipe positions before ordering."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The before-and-after pair is the same bathroom, old then renovated, so a change is easy to judge."),
                ("Vanity and room, together",
                 "When the layout works, open the cabinet designer and plan the vanity storage on the same brief."),
                ("Part of the whole house",
                 "Take the bathroom brief into the AI House Designer and see it against the bedroom and the floor plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your bathroom photo",
                 "Photograph it from the door in daylight, with the shower, basin and floor in frame. Or choose an example image to try the panel."),
                ("Pick a bathroom style, lighting and elements",
                 "Choose one of 8 styles — Modern, Traditional, Minimalist, Scandinavian, Mid-Century, Industrial, Coastal or Japandi — pick a lighting and the fixtures to keep, then name what must stay in the Additional Information box."),
                ("Generate and check the measurements",
                 "Press Generate to see the concept, then measure the real room and check every idea against it."),
            ],
        },
        # Example bathrooms — a plain data list
        # (USER_BATHROOM_EXAMPLES), so later owner images slot in by
        # appending a tuple. No count is promised in the copy: the
        # gallery grows as the owner sends more images.
        "styles": {
            "title": "More bathrooms to try",
            "tiles": list(USER_BATHROOM_EXAMPLES),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Plan the bathroom vanity, drawers and finishes in detail.",
                 "img/tools/interior-kitchen-dark-wood.jpg", "/features/tools/cabinet-design"),
                ("AI Interior Design",
                 "Redesign the adjoining bedroom in the same style.",
                 "img/tools/interior-living-room-wood-furniture.jpg", "/features/interior-design"),
                ("Bedroom Design",
                 "Redesign the adjoining bedroom in the same style.",
                 "img/tools/interior-bedroom-beige.jpg", "/use/ai-bedroom-design"),
                ("AI Room Cleaner",
                 "Empty the bathroom first, then plan the layout on a clean slate.",
                 "img/tools/interior-conservatory-windows.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI bathroom design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the fittings fit my bathroom?",
             "The concept does not measure your room. Measure the wall lengths, door swing and pipe positions, and check the concept against those numbers before ordering."),
            ("Can I keep my existing plumbing?",
             "Say so in the panel: name the WC, basin and shower positions as fixed. Moving waste pipes is a separate job with its own cost."),
            ("What photo works best?",
             "A photo from the doorway in daylight, with the floor visible and the door swing clear. Avoid steam, mirrors catching the flash, and wide-angle distortion."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see your bathroom redesigned?",
            "body": "Upload a photo, pick a style, and compare the layout — free, no login.",
            "button": "Try Bathroom Design now",
        },
        # No studio flagship for this tool (no /ai-bathroom-design page
        # exists), so no studio_link. The thin
        # /features/tools/bathroom-design preset 301s here via
        # ALIASES_ADD below (kitchen pattern).
        "studio_link": None,
    },
    "/use/ai-bedroom-design": {
        # Owner-supplied photos (24 Dec 2026), 7 images, one true
        # pair. Target: the competitor's Bedroom Design workbench
        # screenshot (Screenshot_2026-12-24_182757.png): left panel
        # with tool dropdown, upload box, floor-plan link, Design
        # Style dropdown and Additional Information box; right
        # Preview/History tabs, gold result pill, big before/after
        # slider. Matched in green/white/black — the competitor's
        # red Generate stays green here.
        # Own headline (not the competitor's): same promise, our own words.
        "hero_title": "See your dream bedroom before you change a thing",
        "hero_lead": (
            "Upload a photo of your bedroom, pick a style, and preview "
            "a sleep-friendly layout with colours and lighting to match "
            "— free, no login."
        ),
        "hero_image": USER_BEDROOM_RENOVATED,
        "hero_alt": "The same bedroom renovated — beige walls, bed, nightstands, plants and curtains",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your bedroom",
        "tabs": None,
        # Tool switcher (target screenshot): a dropdown at the top of the
        # panel listing the site's bedroom/interior tools; picking one
        # navigates to that tool's page (tools-v1.js [data-tool-switcher]).
        "tool_switcher": TOOL_SWITCHER_ALL,
        "upload": {
            "label": "Upload your bedroom image",
            # The screenshot promises "Images and PDF • Max 50MB", but
            # the form only accepts JPG/PNG/WebP images, so the hint
            # keeps the honest wording used on the other owner pages.
            "hint": "Click to upload or drag and drop. JPG, PNG or WebP.",
        },
        # Floor-plan link (target screenshot): "Have a floor plan? Try
        # Floor Plan Rendering" under the upload box. It points at the
        # site's real floor plan generator — the template renders it
        # only when a page sets workbench.floor_plan_link.
        "floor_plan_link": {"href": "/floor-plan-generator", "label": "Try Floor Plan Rendering"},
        "groups": [
            # Design Style (target screenshot): a style picker, shown
            # as a dropdown on the competitor's page. This site renders
            # style groups as pill rows (same as the interior and
            # kitchen pages) — the options and the default match the
            # screenshot: Scandinavian is the selected style there.
            # The prompt resolves {style} from this group id
            # (app.py alias map), so it must stay a group, not a select.
            {"id": "design-style", "label": "Design Style", "options": list(STYLES), "default": "Scandinavian"},
        ],
        # Additional Information (target screenshot): the free-text box
        # under Design Style. The template's "notes" box (kitchen
        # pattern) appends the text to the composed prompt via
        # tools-v1.js ([data-prompt-notes]) — it is not a prompt
        # placeholder, so nothing literal can show.
        "notes": {
            "label": "Additional Information",
            "hint": "(Optional)",
            "placeholder": "e.g. Add warm lighting, switch to minimalist furniture, use soft colours, open up the space...",
        },
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            # The screenshot's "Fast & efficient" model note has no slot in
            # the shared select markup, so it is not rendered.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # The one true pair on this page: the SAME bedroom
            # photographed twice — empty old bedroom, then renovated. The
            # modal offers the pair first.
            (USER_BEDROOM_EMPTY_OLD, "Empty old bedroom with peeling floral wallpaper, bare bulb and dirty carpet", "Empty old bedroom"),
            (USER_BEDROOM_RENOVATED, "The same bedroom renovated — beige walls, bed, nightstands, plants and curtains", "Renovated bedroom"),
        ],
        "prompt_template": (
            "Design this bedroom in {style} style for better sleep. Keep "
            "the existing bed position, wardrobe, windows and door swing "
            "— restyle the colours, lighting and furniture to match the style."
        ),
        "photo_preset": ("interiors", "Bedroom design"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME bedroom photographed twice — empty old bedroom
            # (peeling floral wallpaper, bare bulb, dirty carpet), then
            # renovated (beige walls, bed, nightstands, plants,
            # curtains). Direction is empty -> renovated: this tool
            # restyles a bedroom. This is the centrepiece in the
            # preview box, and it is the exact pair in the target
            # screenshot's main before/after.
            "before": USER_BEDROOM_EMPTY_OLD,
            "after": USER_BEDROOM_RENOVATED,
            "before_alt": "Empty old bedroom with peeling floral wallpaper, bare bulb and dirty carpet",
            "after_alt": "The same bedroom renovated — beige walls, bed, nightstands, plants and curtains",
            "wood_tint": False,
        },
        # Result pill (target screenshot): "AI-Generated Result" above
        # the preview slider. Gold, as in the screenshot — the one
        # accent the target keeps; the Generate button stays green.
        "result_pill": "AI-Generated Result",
        "media": None,
        "capabilities": {
            "title": "What the bedroom tool does",
            "eyebrow": "AI BEDROOM DESIGN",
            "headline": "See your dream <span class=\"cap-red\">bedroom</span> before you change a thing",
            "items": [
                ("Sleep-first layouts",
                 "The bed, the light and the quiet corners come first — the layout is planned around rest, not just looks."),
                ("Compare empty and renovated on the same photo",
                 "The same viewpoint shows the difference honestly, before and after, so you can judge the style against your own room."),
                ("Colour and lighting for sleep",
                 "Warm or cool, bright or dim — preview the colour and lighting schemes on your own bedroom before you buy anything."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real bedroom photo per row (Dec 2026, alternating
            # image+text rows): row 1 the beige bedroom — upholstered bed,
            # armchair and big window, a layout planned around rest; row 2
            # the Japandi bedroom — a finished styled room to judge the
            # style against; row 3 the night-blue bedroom — blue panel wall
            # and pendant lamp, colour and lighting for sleep. NO row image
            # is the page hero or a main-slider image: the empty-old /
            # renovated pair is the slider. All three rows also appear as
            # small tiles in the gallery below the workbench — flagged in
            # the batch report. Full image, natural aspect.
            "images": [
                (USER_BEDROOM_BEIGE,
                 "Beige bedroom with an upholstered bed, armchair and a big window",
                 ""),
                (USER_BEDROOM_JAPANDI,
                 "Japandi bedroom with shoji screens, tatami and a low wood bed",
                 ""),
                (USER_BEDROOM_NIGHT_BLUE,
                 "Modern night bedroom with a blue panel wall, city view and a pendant lamp",
                 ""),
            ],
            "bullets": [
                ["The bed, the light and the quiet corners come first",
                 "the layout is planned around rest",
                 "not just looks"],
                ["The same viewpoint shows the difference honestly",
                 "before and after",
                 "so you can judge the style against your own room"],
                ["Warm or cool, bright or dim",
                 "preview the colour and lighting schemes on your own bedroom",
                 "before you buy anything"],
            ],
            "icons": ["scan", "sparkle", "palette"],
        },
        "why": {
            "title": "Why plan your bedroom here",
            "items": [
                ("Free, no account",
                 "Try bedroom ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure before you order",
                 "The concept is a starting point — always check the real wall lengths, door swing and bed size before ordering."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The before-and-after pair is the same bedroom, empty then renovated, so a change is easy to judge."),
                ("Wardrobe and room, together",
                 "When the layout works, open the cabinet designer and plan the wardrobe storage on the same brief."),
                ("Part of the whole house",
                 "Take the bedroom brief into the AI House Designer and see it against the bathroom and the floor plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your bedroom photo",
                 "Photograph it from a corner in daylight, with the bed, wardrobe and door in frame. Or choose an example image to try the panel."),
                ("Pick a bedroom style",
                 "Choose one of 8 styles — Scandinavian, Modern, Minimalist, Traditional, Mid-Century, Industrial, Coastal or Japandi — then name what must stay in the Additional Information box."),
                ("Generate and compare",
                 "Press Generate to see the concept, then drag the slider to compare it with the room as it is now — and measure the real room before ordering."),
            ],
        },
        # Example bedrooms — a plain data list
        # (USER_BEDROOM_EXAMPLES), so later owner images slot in by
        # appending a tuple. No count is promised in the copy: the
        # gallery grows as the owner sends more images.
        "styles": {
            "title": "More bedrooms to try",
            "tiles": list(USER_BEDROOM_EXAMPLES),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Plan the wardrobe, drawers and finishes in detail.",
                 "img/tools/interior-kitchen-wood-peninsula.jpg", "/features/tools/cabinet-design"),
                ("AI Interior Design",
                 "Redesign the adjoining living area in the same style.",
                 "img/tools/interior-living-room-couch-tv.jpg", "/features/interior-design"),
                ("Living Room Design",
                 "Restyle the living room in the same style as the bedroom.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/tools/living-room-design"),
                ("AI Room Cleaner",
                 "Empty the bedroom first, then plan the layout on a clean slate.",
                 "img/tools/interior-bedroom-grey-carpet.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI bedroom design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the furniture fit my bedroom?",
             "The concept does not measure your room. Measure the wall lengths, door swing and bed size, and check the concept against those numbers before ordering."),
            ("Can I keep my existing wardrobe?",
             "Say so in the panel: name the wardrobe and bed position as fixed, and the concept works around them."),
            ("What photo works best?",
             "A corner photo in daylight, with the bed, wardrobe and door all visible. Avoid photos taken at night or with a strong flash."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see your dream bedroom?",
            "body": "Upload a photo, pick a style, and preview the new room — free, no login.",
            "button": "Try Bedroom Design now",
        },
        # No studio flagship for this tool (no /ai-bedroom-design page
        # exists), so no studio_link. The thin
        # /features/tools/bedroom-design preset 301s here via
        # ALIASES_ADD below (kitchen pattern).
        "studio_link": None,
    },
}


def _short_page(**overrides):
    """Build a shorter workbench entry (capabilities 3, why 6, steps 3,
    FAQ 6) around the site's example-room pair. The slider is always the
    interior pair, labelled as the site's example room — no true pair
    exists for these rooms. Per-page values arrive in overrides."""
    entry = {
        "badges": ["Your photo is only used for your design"],
        "tabs": None,
        "tool_switcher": TOOL_SWITCHER_ALL,
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": None,
        "slider": None,
        "media": None,
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-modern-kitchen.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-empty-room-hardwood.jpg", "/features/declutter-empty-room"),
            ],
        },
        "studio_link": None,
    }
    entry.update(overrides)
    return entry


WORKBENCH.update({
    "/features/tools/home-decor-ideas": _short_page(
        hero_title="Home decor ideas — a coordinated room, not a shopping list",
        hero_lead=(
            "Get a decor concept with a coordinated palette, lighting and "
            "furnishings for your room. Repeat one material, leave a clear "
            "focal point, and check the idea against your real room before "
            "buying anything."
        ),
        hero_image="img/tools/interior-furnished-living-room-sofa-chairs.jpg",
        hero_alt="Furnished living room with a sofa and chairs",
        hero_section_image="img/tools/interior-living-room-plant-filled.jpg",
        hero_section_alt="Living room decorated with plants and soft furnishings",
        panel_title="Find your decor idea",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "decor-focus", "label": "Decor focus",
             "options": ["Whole Room", "Seating Area", "Wall & Art", "Lighting", "Textiles & Rugs", "Plants & Display"],
             "default": "Whole Room"},
        ],
        prompt_template=(
            "Create a home decor concept for this room in {style} style. "
            "Coordinated palette, lighting and furnishings. Keep the existing "
            "openings and room dimensions."
        ),
        photo_preset=("interiors", "Home decor ideas"),
        capabilities={
            "title": "What decor ideas give you",
            "eyebrow": "HOME DECOR IDEAS",
            "headline": "A coordinated <span class=\"cap-red\">room</span>, not a shopping list",
            "items": [
                ("One palette for the whole room",
                 "Wall, textiles, lighting and furniture in one direction, so the room reads as a whole instead of a collection of buys."),
                ("A focal point, not clutter",
                 "One thing to look at first — the sofa wall, the window, the art — and everything else supporting it."),
                ("Ideas sized to your room",
                 "The concept is built from your photo, so a rug, lamp or shelf is judged against your actual wall and floor."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the plant-filled living room —
            # plants and soft furnishings in one direction; row 2 the
            # beige-sofa living room — the seating area as the focal
            # point; row 3 the neutral-cushion bedroom — textiles and a
            # lamp, sized to the room. NO row image is the page hero.
            # All three rows also appear elsewhere on the page (row 1 is
            # the hero-section image, rows 2 and 3 are explore cards) —
            # flagged in the batch report. Full image, natural aspect.
            "images": [
                ("img/tools/interior-living-room-plant-filled.jpg",
                 "Living room decorated with plants and soft furnishings",
                 ""),
                ("img/tools/interior-living-room-beige-sofa.jpg",
                 "Living room with beige sofas around a coffee table",
                 ""),
                ("img/tools/interior-bedroom-neutral-cushions.jpg",
                 "Bedroom with patterned wallpaper, floral cushions and a bedside lamp",
                 ""),
            ],
            "bullets": [
                ["Wall, textiles, lighting and furniture in one direction",
                 "so the room reads as a whole",
                 "instead of a collection of buys"],
                ["One thing to look at first",
                 "the sofa wall, the window, the art",
                 "and everything else supporting it"],
                ["The concept is built from your photo",
                 "so a rug, lamp or shelf is judged against your actual wall",
                 "and floor"],
            ],
            "icons": ["palette", "sparkle", "scan"],
        },
        why={
            "title": "Why find decor ideas here",
            "items": [
                ("Free, no account",
                 "Try decor ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Decide before you spend",
                 "A concept costs nothing; the wrong rug does not. Compare the idea against your room first."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Every room, one panel",
                 "Living room, bedroom, office and more — the same panel works for each one."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Part of the whole house",
                 "When the decor works, open the same brief in the AI House Designer and carry the palette through the plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph it in daylight, with the wall or corner you want to decorate in frame. Or choose an example image to try the panel."),
                ("Choose the style and focus",
                 "Pick one of 8 styles and what to focus on — the whole room, the seating, the wall, the lighting."),
                ("Generate and check it in the room",
                 "Press Generate to see the concept, then compare the colours and sizes against the real room before buying."),
            ],
        },
        faq=[
            ("Are home decor ideas free here?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Do I need a photo?",
             "No — you can start from a style and focus alone. Adding your own photo makes the concept match your room's shape and light."),
            ("Will the decor fit my room?",
             "It is a concept, not a measured drawing. Check furniture sizes, rug dimensions and clearances against your real measurements before buying."),
            ("Can I try the same idea in another room?",
             "Yes. Use the same style in the panel with a photo of the other room, and the palette carries across while the layout follows the new room."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        cta={
            "title": "Ready to find your decor idea?",
            "body": "Upload a photo, pick a style, and see the concept — free, no login.",
            "button": "Try Home Decor Ideas now",
        },
        explore={
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-living-room-beige-sofa.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-kitchen-oak-niches.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-bedroom-neutral-cushions.jpg", "/features/declutter-empty-room"),
            ],
        },
    ),
    "/features/tools/window-design": _short_page(
        hero_title="Window design — light, frames and treatments that fit the opening",
        hero_lead=(
            "Compare window frames and treatments on a photo of your own "
            "room. Keep the existing openings, match the trim to the room, "
            "and check the light at different times of day."
        ),
        hero_image="img/tools/interior-sunroom-large-windows.jpg",
        hero_alt="Bright empty sunroom with large windows on two walls and a ceiling fan",
        hero_section_image="img/tools/interior-conservatory-windows.jpg",
        hero_section_alt="Bright conservatory with large windows and daylight",
        panel_title="Design your windows",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        # Dec 27 2026, 01:10 IST: the upload strip opens the "Choose an
        # Image" modal. The 8 example images arrived from the owner
        # (gemini-watermark-cleaned zip, 01:12 IST) and are listed here
        # in the competitor's Examples-tab order: modern timber house,
        # black modern house, blue house with garage, brick house at
        # dusk, backyard with fire pit, garden with rose arch, pool
        # and patio, courtyard with pond. Same "Choose an Image" modal
        # as the other pages (Uploads / Designs / Examples), no sign-in.
        # The strip handler in tools-v1.js already opens the modal
        # when one exists; the modal's Choose File targets the main
        # strip input — no JS change needed.
        example_images=[
            ("img/tools/user-window-example-01.png",
             "Modern timber and concrete house with sliding glass doors", "Modern timber house"),
            ("img/tools/user-window-example-02.png",
             "Black modern house with a timber front door and large windows", "Black modern house"),
            ("img/tools/user-window-example-03.png",
             "Blue two-storey house with white trim, porch and garage", "Blue house with garage"),
            ("img/tools/user-window-example-04.png",
             "Brick house at dusk with lit windows and a pergola", "Brick house at dusk"),
            ("img/tools/user-window-example-05.png",
             "Brick house backyard with a fire pit sofa and string lights", "Backyard with fire pit"),
            ("img/tools/user-window-example-06.png",
             "White house garden with flowers and a rose arch", "Garden with rose arch"),
            ("img/tools/user-window-example-07.png",
             "Backyard swimming pool with loungers and umbrellas", "Pool and patio"),
            ("img/tools/user-window-example-08.png",
             "Modern courtyard with a pond, stepping stones and a fire pit", "Courtyard with pond"),
        ],
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "window-treatment", "label": "Window treatment",
             "options": ["Sheer Curtains", "Timber Shutters", "Roller Blinds", "Linen Drapes", "No Treatment"],
             "default": "Sheer Curtains"},
        ],
        prompt_template=(
            "Update the window frames and treatments in this room in {style} "
            "style. Preserve the existing openings. Keep the daylight and the "
            "view."
        ),
        photo_preset=("interiors", "Window design"),
        capabilities={
            "title": "What the window tool does",
            "eyebrow": "WINDOW DESIGN",
            "headline": "Light, frames and treatments that fit the <span class=\"cap-red\">opening</span>",
            "items": [
                ("Keeps the opening, changes the frame",
                 "The window stays where it is. The frame, trim and treatment are what change — so the light and view survive."),
                ("Matches the treatment to the room",
                 "Sheers for soft light, shutters for control, drapes for warmth — judged against your actual window and wall."),
                ("Checks the light, not just the look",
                 "A treatment that blocks the afternoon sun is a different choice from one that frames a view. The concept shows both."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the conservatory — a wall of large
            # windows, the opening itself; row 2 the dark living room —
            # a tall window with sheer curtains, the treatment matched to
            # the room; row 3 the comfort bedroom — curtained windows in
            # daylight, the light check. NO row image is the page hero.
            # All three rows also appear elsewhere on the page (row 1 is
            # the hero-section image, rows 2 and 3 are explore cards) —
            # flagged in the batch report. Full image, natural aspect.
            "images": [
                ("img/tools/interior-conservatory-windows.jpg",
                 "Bright conservatory with large windows and daylight",
                 ""),
                ("img/tools/interior-living-room-furniture.jpg",
                 "Dark living room with a fireplace, chandelier and a tall window with sheer curtains",
                 ""),
                ("img/tools/interior-bedroom-comfort-bed.jpg",
                 "Bedroom with a bed, curtained windows and a ceiling fan",
                 ""),
            ],
            "bullets": [
                ["The window stays where it is",
                 "The frame, trim and treatment are what change",
                 "so the light and view survive"],
                ["Sheers for soft light",
                 "shutters for control, drapes for warmth",
                 "judged against your actual window and wall"],
                ["A treatment that blocks the afternoon sun",
                 "is a different choice from one that frames a view",
                 "The concept shows both"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        why={
            "title": "Why plan windows here",
            "items": [
                ("Free, no account",
                 "Try window ideas without signing up or paying. The panel above works on the example photos right now."),
                ("The opening stays put",
                 "Windows are structural. The tool works inside the opening you have, instead of inventing a new one."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Light first, fabric second",
                 "The concept keeps the daylight in the picture, so a treatment is judged by the light it leaves, not only by its colour."),
                ("Part of the whole house",
                 "When the windows work, open the same brief in the AI House Designer and see them on the elevation and floor plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the window wall in daylight, straight on, with the floor visible at the bottom. Or choose an example image to try the panel."),
                ("Choose the style and treatment",
                 "Pick one of 8 styles and a window treatment, then name the frame and trim you want to keep."),
                ("Generate and check the light",
                 "Press Generate to see the concept, then look at the real window in morning and evening light before deciding."),
            ],
        },
        faq=[
            ("Is the window design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Can it move or enlarge my window?",
             "No — the tool works inside the opening you have. Moving or enlarging a window is structural work that needs a professional and local approval."),
            ("What photo works best?",
             "A straight-on photo of the window wall in daylight, with the floor visible at the bottom. Avoid wide-angle distortion and photos taken at an angle."),
            ("Will the treatment block my light?",
             "The concept shows the treatment in place, but check the real fabric against your window: hold a sample up at the times of day you use the room."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        cta={
            "title": "Ready to rethink your windows?",
            "body": "Upload a photo, pick a treatment, and see the light — free, no login.",
            "button": "Try Window Design now",
        },
        explore={
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-living-room-furniture.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-kitchen-blush-island.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-bedroom-comfort-bed.jpg", "/features/declutter-empty-room"),
            ],
        },
    ),
    "/features/tools/flooring-design": _short_page(
        hero_title="Flooring design — see the floor before you lay it",
        hero_lead=(
            "Compare floor finishes on a photo of your own room. Oak planks, "
            "tile, stone or concrete — judged against your actual light, "
            "walls and furniture, not a showroom sample alone."
        ),
        hero_image="img/tools/interior-empty-room-hardwood.jpg",
        hero_alt="Bright empty room with polished hardwood floors, light tan walls and a large window",
        hero_section_image="img/tools/interior-bedroom-grey-carpet.jpg",
        hero_section_alt="Bedroom with a grey carpet floor",
        panel_title="Design your floor",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "floor-finish", "label": "Floor finish",
             "options": ["Oak Planks", "Herringbone Wood", "Polished Concrete", "Terracotta Tile", "Marble", "Laminate"],
             "default": "Oak Planks"},
        ],
        prompt_template=(
            "Replace the floor finish in this room in {style} style. "
            "Follow the perspective of the room. Preserve the walls, "
            "openings and daylight."
        ),
        photo_preset=("interiors", "Flooring design"),
        capabilities={
            "title": "What the flooring tool does",
            "eyebrow": "FLOORING DESIGN",
            "headline": "See the <span class=\"cap-red\">floor</span> before you lay it",
            "items": [
                ("Shows the finish in your room",
                 "The same floor direction, the same light, the same walls — only the finish changes, so the comparison is honest."),
                ("Follows the room's perspective",
                 "Planks and tiles run with the room's lines, so the scale of the finish is judged the way it would look laid."),
                ("Compares finishes side by side",
                 "Oak against concrete, tile against timber — on the same photo, so the difference is the finish, not the room."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the grey-carpet bedroom — the carpet
            # finish itself, in the room's own light; row 2 the brown-couch
            # living room — marble floor and rug running with the room's
            # lines; row 3 the minimalist-light bedroom — a wood floor and
            # window seat, a third finish to compare. NO row image is the
            # page hero. All three rows also appear elsewhere on the page
            # (row 1 is the hero-section image, rows 2 and 3 are explore
            # cards) — flagged in the batch report. Full image, natural
            # aspect.
            "images": [
                ("img/tools/interior-bedroom-grey-carpet.jpg",
                 "Bedroom with a grey carpet floor",
                 ""),
                ("img/tools/interior-living-room-brown-couch.jpg",
                 "Ornate living room with sofas, a rug and a marble floor",
                 ""),
                ("img/tools/interior-bedroom-minimalist-light.jpg",
                 "Minimalist bedroom with a wood floor, window seat and track lighting",
                 ""),
            ],
            "bullets": [
                ["The same floor direction, the same light, the same walls",
                 "only the finish changes",
                 "so the comparison is honest"],
                ["Planks and tiles run with the room's lines",
                 "so the scale of the finish is judged",
                 "the way it would look laid"],
                ["Oak against concrete, tile against timber",
                 "on the same photo",
                 "so the difference is the finish, not the room"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        why={
            "title": "Why plan flooring here",
            "items": [
                ("Free, no account",
                 "Try floor finishes without signing up or paying. The panel above works on the example photos right now."),
                ("Decide before you order",
                 "Flooring is bought by the square metre and laid for years. Compare the finish in your room first."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Check it against a real sample",
                 "The concept shows the direction; a real sample in your room, in your light, confirms the colour and texture."),
                ("Part of the whole house",
                 "When the floor works, open the same brief in the AI House Designer and carry the finish through the plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the room from a corner in daylight, with as much floor visible as possible. Or choose an example image to try the panel."),
                ("Choose the style and finish",
                 "Pick one of 8 styles and a floor finish, then name what must stay — the walls, the skirting, the door."),
                ("Generate and check a real sample",
                 "Press Generate to see the concept, then compare a real sample of the finish in your room before ordering."),
            ],
        },
        faq=[
            ("Is the flooring design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the floor finish match the photo exactly?",
             "No — it is a concept. Colours on screen describe a direction and may not match a product sample. Check a real sample in your room, in daylight and evening light."),
            ("How much flooring do I need?",
             "Measure the net room area — for example, a 4 m by 3 m room starts with 12 square metres before cuts and supplier allowance. Ask the supplier for coverage and waste allowance before ordering."),
            ("Can I compare two finishes?",
             "Yes. Generate one finish, then pick another in the panel and generate again on the same photo — the room stays the same, only the finish changes."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        cta={
            "title": "Ready to see a new floor in your room?",
            "body": "Upload a photo, pick a finish, and compare it — free, no login.",
            "button": "Try Flooring Design now",
        },
        explore={
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-living-room-brown-couch.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-kitchen-plants-island.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-bedroom-minimalist-light.jpg", "/features/declutter-empty-room"),
            ],
        },
    ),
    "/features/tools/ceiling-design": _short_page(
        hero_title="Ceiling design — finish and light the fifth wall",
        hero_lead=(
            "Compare ceiling finishes and layered lighting on a photo of "
            "your own room. Sketch the fixtures around the ceiling you have, "
            "and keep the room's proportions in view."
        ),
        hero_image="img/tools/interior-wide-panoramic.jpg",
        hero_alt="Wide living room with chairs near a lamp and a wooden bookcase",
        hero_section_image="img/tools/interior-dining-room-wooden-set.jpg",
        hero_section_alt="Dining room with a white ceiling and a statement chandelier",
        panel_title="Design your ceiling",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "ceiling-finish", "label": "Ceiling finish",
             "options": ["Flat White", "Timber Beams", "Coffered", "False Ceiling with Cove Light", "Exposed Concrete"],
             "default": "Flat White"},
        ],
        prompt_template=(
            "Propose a ceiling finish and layered lighting for this room in "
            "{style} style. Preserve the room proportions and the existing "
            "openings."
        ),
        photo_preset=("interiors", "Ceiling design"),
        capabilities={
            "title": "What the ceiling tool does",
            "eyebrow": "CEILING DESIGN",
            "headline": "Finish and light the fifth <span class=\"cap-red\">wall</span>",
            "items": [
                ("Shows the ceiling in your room",
                 "The finish and the lights are placed on your actual ceiling height and shape, not a generic render."),
                ("Layers the lighting",
                 "Task light where you read or work, ambient light for the room, accent light for a wall or shelf — planned together."),
                ("Keeps the proportions honest",
                 "A low ceiling and a double-height room take different treatments. The concept works with the height you have."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the dining room — white ceiling and
            # statement chandelier on the room's actual height; row 2 the
            # two-tone kitchen — under-cabinet task lighting where the work
            # happens. NO row image is the page hero. Row 3 has NO image:
            # the only other fitting image in this entry is the grey-walls
            # bedroom, and it is the wall page's row 1 — no file in two
            # sections' rows — so the row renders text-only and this is
            # reported honestly. Both row images also appear elsewhere on
            # the page (row 1 is the hero-section image, row 2 an explore
            # card) — flagged in the batch report. Full image, natural
            # aspect.
            "images": [
                ("img/tools/interior-dining-room-wooden-set.jpg",
                 "Dining room with a white ceiling and a statement chandelier",
                 ""),
                ("img/tools/interior-kitchen-two-tone.jpg",
                 "Kitchen with navy lower cabinets, white uppers and under-cabinet lighting",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["The finish and the lights",
                 "are placed on your actual ceiling height and shape",
                 "not a generic render"],
                ["Task light where you read or work",
                 "ambient light for the room",
                 "accent light for a wall or shelf"],
                ["A low ceiling and a double-height room",
                 "take different treatments",
                 "The concept works with the height you have"],
            ],
            "icons": ["scan", "sparkle", "palette"],
        },
        why={
            "title": "Why plan ceilings here",
            "items": [
                ("Free, no account",
                 "Try ceiling ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Light before fittings",
                 "Choose the lighting for tasks before accents, then sketch the ceiling around the fixtures — not the other way round."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Mind the services above",
                 "Wiring, fans and air-conditioning decide what a ceiling can carry. The tool shows the look; your electrician confirms the layout."),
                ("Part of the whole house",
                 "When the ceiling works, open the same brief in the AI House Designer and see it against the floor plan and section."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the room from a corner in daylight, with the ceiling and the main light visible. Or choose an example image to try the panel."),
                ("Choose the style and finish",
                 "Pick one of 8 styles and a ceiling finish, then name what must stay — the fan, the height, the beams."),
                ("Generate and check the services",
                 "Press Generate to see the concept, then check wiring, fan and air-conditioning positions before deciding."),
            ],
        },
        faq=[
            ("Is the ceiling design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Can it lower my ceiling?",
             "The concept can show a false ceiling, but the real work changes headroom, wiring and ventilation. Check the finished height and services with a professional before committing."),
            ("What photo works best?",
             "A corner photo in daylight, with the ceiling, the main light fitting and the walls all visible. Keep the camera level."),
            ("How do I choose the lighting?",
             "Start with the tasks: reading, cooking, working. Place task light for those first, then ambient and accent light around them."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        cta={
            "title": "Ready to finish your ceiling?",
            "body": "Upload a photo, pick a finish, and see the lighting — free, no login.",
            "button": "Try Ceiling Design now",
        },
        explore={
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-living-room-white-couch.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-kitchen-two-tone.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-bedroom-grey-walls.jpg", "/features/declutter-empty-room"),
            ],
        },
    ),
    "/features/tools/wall-design": _short_page(
        hero_title="Wall design — panelling, paint and texture that fit the wall",
        hero_lead=(
            "Explore wall panelling and paint finishes on a photo of your own "
            "room. Keep the openings and the perspective, and compare the "
            "finish in your light before buying a full batch."
        ),
        hero_image="img/tools/interior-furnished-living-room.jpg",
        hero_alt="Furnished loft living room with an emerald sofa against a brick wall",
        hero_section_image="img/tools/interior-bedroom-grey-walls.jpg",
        hero_section_alt="Bedroom with grey feature walls",
        panel_title="Design your walls",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "wall-finish", "label": "Wall finish",
             "options": ["Paint", "Wall Panelling", "Exposed Brick", "Wallpaper", "Lime Plaster", "Timber Cladding"],
             "default": "Paint"},
        ],
        prompt_template=(
            "Explore wall panelling and paint finishes for this room in "
            "{style} style. Preserve the openings and the original "
            "perspective."
        ),
        photo_preset=("interiors", "Wall design"),
        capabilities={
            "title": "What the wall tool does",
            "eyebrow": "WALL DESIGN",
            "headline": "Panelling, paint and texture that fit the <span class=\"cap-red\">wall</span>",
            "items": [
                ("Shows the finish on your wall",
                 "Panelling, paint or brick is placed on your actual wall, with your window and door in place — not a showroom swatch."),
                ("Keeps the openings where they are",
                 "The door, window and fixed joinery stay put. Only the surface between them changes."),
                ("Compares finishes in your light",
                 "The same wall in daylight and under your lamps can look like two different colours. The concept keeps your light in view."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the grey-walls bedroom — the grey
            # feature wall itself; row 2 the leather-sofa living room —
            # the doorway and hall opening in place; row 3 the black-gloss
            # kitchen — glossy black and white finishes in daylight. NO row
            # image is the page hero. All three rows also appear elsewhere
            # on the page (row 1 is the hero-section image, rows 2 and 3
            # are explore cards) — flagged in the batch report. Full image,
            # natural aspect.
            "images": [
                ("img/tools/interior-bedroom-grey-walls.jpg",
                 "Bedroom with grey feature walls",
                 ""),
                ("img/tools/interior-living-room-leather.jpg",
                 "Living room with a brown leather sofa and a doorway to the hall",
                 ""),
                ("img/tools/interior-kitchen-black-gloss.jpg",
                 "Kitchen with black gloss cabinets, white cupboards and a wood island",
                 ""),
            ],
            "bullets": [
                ["Panelling, paint or brick is placed on your actual wall",
                 "with your window and door in place",
                 "not a showroom swatch"],
                ["The door, window and fixed joinery stay put",
                 "Only the surface between them changes",
                 "The door, window and fixed joinery"],
                ["The same wall in daylight and under your lamps",
                 "can look like two different colours",
                 "The concept keeps your light in view"],
            ],
            "icons": ["palette", "scan", "sparkle"],
        },
        why={
            "title": "Why plan walls here",
            "items": [
                ("Free, no account",
                 "Try wall finishes without signing up or paying. The panel above works on the example photos right now."),
                ("Start with the strong material",
                 "If the room already has patterned tile or exposed brick, start the palette with that material and build around it."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Check swatches in the room",
                 "The concept shows the direction; place real samples beside one another on the wall, in daylight and evening light."),
                ("Part of the whole house",
                 "When the wall works, open the same brief in the AI House Designer and carry the finish through the plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the wall in daylight, straight on, with the floor visible at the bottom. Or choose an example image to try the panel."),
                ("Choose the style and finish",
                 "Pick one of 8 styles and a wall finish, then name what must stay — the door, the window, the skirting."),
                ("Generate and check real samples",
                 "Press Generate to see the concept, then compare real samples on the wall before buying a full batch."),
            ],
        },
        faq=[
            ("Is the wall design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the paint colour match the photo?",
             "No — it is a concept. Colours on screen describe a direction and may not match a product swatch. Compare paint at the window and in the far corner, in daylight and evening light, before buying."),
            ("Can it change a wall with a door or window?",
             "Yes — the finish is applied around the opening, and the opening itself stays where it is. Moving a door or window is structural work."),
            ("What photo works best?",
             "A straight-on photo of the wall in daylight, with the floor visible at the bottom. Avoid wide-angle distortion and photos taken at an angle."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        cta={
            "title": "Ready to rethink your walls?",
            "body": "Upload a photo, pick a finish, and see the wall — free, no login.",
            "button": "Try Wall Design now",
        },
        explore={
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-living-room-leather.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-kitchen-black-gloss.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-bathroom-minimalist-light.jpg", "/features/declutter-empty-room"),
            ],
        },
    ),
})

WORKBENCH.update({
    "/features/declutter-empty-room": {
        # Own headline (not the competitor's "Clear Your Room of All
        # Furniture"): same promise, our own words.
        "hero_title": "See your room empty, before you redesign it",
        "hero_lead": (
            "Remove the sofa, the rug, the clutter — and see the room itself. "
            "An empty room is the honest starting point for any redesign."
        ),
        "hero_image": USER_CLEANER_LIVING_EMPTY,
        "hero_alt": "The same living room empty after the furniture was removed",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Clean your room",
        "tool_switcher": TOOL_SWITCHER_ALL,
        "result_pill": "AI-Generated Result",
        "tabs": None,
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        "groups": [
            {"id": "room-type", "label": "Room type",
             "options": ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Office", "Dining Room"],
             "default": "Living Room"},
        ],
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # Main pair first, then the sage pair — both are the pairs a
            # visitor sees in the sliders below.
            (USER_CLEANER_LIVING_FURNISHED, "Living room furnished with a beige sofa, coffee table and rug", "Furnished living room"),
            (USER_CLEANER_LIVING_EMPTY, "The same living room empty, dark wood floor kept", "The same living room empty"),
            (USER_CLEANER_SAGE_FURNISHED, "Sage-green room furnished with grey sofas and a round coffee table", "Furnished sage-green room"),
            (USER_CLEANER_SAGE_EMPTY, "The same sage-green room empty, light wood floor kept", "The same sage-green room empty"),
        ],
        "prompt_template": (
            "Remove the freestanding furniture and restore the floor and "
            "walls behind it in this {room-type}. Keep the installed fixtures, "
            "doors and windows."
        ),
        "photo_preset": ("interiors", "Furniture removal"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME living room photographed twice — furnished, then
            # empty. Direction is REVERSED from the interior/cabinet
            # pages: this tool removes furniture, so Before is the
            # furnished room and After is the empty one. This is the
            # pair in the owner's target screenshot, so it is the
            # centrepiece in the preview box.
            "before": USER_CLEANER_LIVING_FURNISHED,
            "after": USER_CLEANER_LIVING_EMPTY,
            "before_alt": "Living room furnished with a beige sofa, coffee table, rug and curtains",
            "after_alt": "The same living room empty, dark wood floor, window and doorway kept",
            "wood_tint": False,
        },
        # More true pairs below the workbench, rendered by the template's
        # extra_sliders section. Append to USER_CLEANER_EXTRA_SLIDERS
        # to add another pair — no template change needed.
        "extra_sliders": USER_CLEANER_EXTRA_SLIDERS,
        "media": None,
        "capabilities": {
            "title": "What the room cleaner does",
            "eyebrow": "ROOM CLEANER",
            "headline": "Empty the <span class=\"cap-red\">room</span> in one click",
            "items": [
                ("Removes furniture in one go",
                 "Sofas, chairs, rugs and loose clutter are taken out of the photo, so you can judge the room instead of the things in it."),
                ("Keeps the room itself",
                 "Walls, floor, doors and windows stay where they are. The empty room should still be recognisably your room."),
                ("Works for any room",
                 "Living room, bedroom, kitchen, bathroom, office or dining room — the same panel clears each one."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real room-cleaner photo per row (Dec 2026,
            # alternating image+text rows): row 1 the sage-green empty
            # room — bare wood floor, art kept on the walls, the room
            # after the furniture is out; row 2 the open-plan empty
            # room and kitchen — walls, floor, kitchen units and door
            # all kept; row 3 the seaview empty room — a different
            # room type, glass doors to the sea, the "any room" proof.
            # Three DIFFERENT rooms, one image each; none is the hero
            # (living empty) or the main slider pair. Each also
            # appears as the after-half of its own extra slider below
            # the workbench — the cleaner has only 8 images and all 8
            # are in sliders/hero, so no fully-unused image exists.
            # Full image, natural aspect. Bullets drawn only from each
            # row's own copy; no new words. No captions (no figcaption
            # in the competitor rows).
            "images": [
                (USER_CLEANER_SAGE_EMPTY,
                 "The same sage-green room empty, light wood floor kept",
                 ""),
                (USER_CLEANER_OPENPLAN_EMPTY,
                 "Open-plan living room and kitchen empty, dark wood floor, white kitchen units and door kept",
                 ""),
                (USER_CLEANER_SEAVIEW_EMPTY,
                 "Seaview room empty, tiled floor and glass doors to the sea kept",
                 ""),
            ],
            "bullets": [
                ["Sofas, chairs, rugs and loose clutter",
                 "Taken out of the photo",
                 "Judge the room instead of the things in it"],
                ["Walls, floor, doors and windows stay where they are",
                 "The empty room",
                 "should still be recognisably your room"],
                ["Living room, bedroom, kitchen, bathroom, office or dining room",
                 "The same panel clears each one"],
            ],
            "icons": ["sparkle", "scan", "palette"],
        },
        "why": {
            "title": "Why empty the room first",
            "items": [
                ("Free, no account",
                 "Try it on the example photos right now, without signing up or paying."),
                ("See the real space",
                 "Furniture hides the size of a room. Empty, you can see the light, the proportions and the awkward corners."),
                ("Faster redesigns",
                 "Every other tool on this site works better from an empty photo — interior design, cabinets and virtual tours included."),
                ("Your photo is only used for your design",
                 "Your photo is only used to make your design."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the furnished room next to the empty one, so you can check what was kept."),
                ("Part of the whole house",
                 "When the room is empty, open the same brief in the AI House Designer and plan the room from scratch."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Pick the room type",
                 "Living room, bedroom, kitchen, bathroom, office or dining room — the cleaner keeps the surfaces that belong to that room."),
                ("Generate and download",
                 "Press Generate to see the worked example, then use the empty photo as the starting point for your redesign."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Furnish the empty room again, in a style you choose.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan cabinets and storage on the clean, empty wall.",
                 "img/tools/interior-kitchen-contemporary.jpg", "/features/tools/cabinet-design"),
                ("AI Virtual Tour",
                 "Turn the empty room into a short walkthrough video.",
                 "img/collections/village-house-design.webp", "/features/image-to-video"),
            ],
        },
        "faq": [
            ("Is the AI room cleaner free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("What does it remove?",
             "Furniture and loose objects — sofas, chairs, tables, rugs, clutter. Fixed things like doors, windows, radiators and built-in storage stay."),
            ("Will the floor under the sofa look real?",
             "It is rebuilt as a visual guess from the visible floor around it. It usually looks right in a photo, but check it against the real room before relying on the colour or condition."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What do I do with the empty room?",
             "Use it as the starting photo for the interior designer, the cabinet tool or the virtual tour — all three work better from an empty room."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see your room empty?",
            "body": "Upload a photo and clear the furniture — free, no login.",
            "button": "Try Room Cleaner now",
        },
        "studio_link": None,
    },
    "/features/tools/cabinet-design": {
        # Own headline (not the competitor's "Visualize Custom Cabinet
        # Designs in Your Space"): same promise, our own words.
        "hero_title": "See new cabinets in your room before you buy",
        "hero_lead": (
            "Upload a photo of your kitchen, bathroom, walk-in closet or "
            "built-in storage, choose the cabinet type, colour and finish, "
            "and compare the look before you order anything."
        ),
        # Hero second button (Dec 2026 video flow): the cabinet hero
        # points at the ideas grid below instead of How It Works.
        "hero_second_button": ("Explore Cabinet Design Ideas", "#wb-ideas-title"),
        "hero_image": USER_CABINET_VANITY_WHITE2,
        "hero_alt": "The same bathroom vanity in white with a marble top",
        # Badges (Dec 2026, standing rule): "Free to try" / "No signup"
        # are gone from every section — only the photo-privacy line stays.
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your cabinets",
        "tool_switcher": TOOL_SWITCHER_ALL,
        "result_pill": "AI-Generated Result",
        # Template / Custom tabs (Dec 2026, competitor pattern): Template
        # holds the pickers; Custom holds Describe + prompt chips +
        # Enhance Prompt. The shared MODEL/ratio/count selects render
        # below the tabs (shared: True) so both tabs see them.
        "tabs": [("template", "Template"), ("custom", "Custom")],
        "upload": {
            "label": "Upload a cabinet or room photo",
            "hint": "JPG, PNG or WebP.",
        },
        # Describe box (Dec 2026): the shared "Describe the result"
        # textarea moves INTO the Custom tab (prompt_tab) with the
        # competitor's label and placeholder.
        "prompt_field": {
            "label": "Describe Your Cabinet Changes",
            "hint": "",
            "placeholder": "Choose a template below or describe the cabinet changes you want…",
        },
        "prompt_tab": "custom",
        "groups": [
            {"id": "cabinet-type", "label": "Space Type", "tab": "template",
             "default": "Kitchen Cabinets",
             "modal": {
                 "id": "cabinet-type-modal", "title": "Choose Space Type",
                 "pick": "option", "button_label": "Choose",
                 "tiles": [
                     {"label": "Kitchen Cabinets",
                      "image": USER_CABINET_KITCHEN_MODERN,
                      "alt": "Modern kitchen with beige flat-front cabinets"},
                     {"label": "Bathroom Vanity",
                      "image": USER_CABINET_VANITY_WHITE2,
                      "alt": "White bathroom vanity with a marble top"},
                     {"label": "Wardrobe",
                      "image": USER_CABINET_CLOSET_BUILTIN,
                      "alt": "Built-in white and wood wardrobes"},
                     {"label": "Walk-in Closet",
                      "image": USER_CABINET_CLOSET_WALKIN,
                      "alt": "Walk-in closet with a centre island"},
                     {"label": "Built-in Storage",
                      "image": USER_CABINET_BUILTIN_FIREPLACE,
                      "alt": "Built-in bookshelves around a fireplace"},
                     # No TV-unit photo in the 22 — label-only tile, never
                     # a wrong-room photo, never a grey blank.
                     {"label": "TV Unit"},
                 ],
             }},
            {"id": "cabinet-style", "label": "Design Style", "tab": "template",
             "default": "Modern",
             "modal": {
                 "id": "cabinet-style-modal", "title": "Choose Design Style",
                 "pick": "option", "button_label": "Choose",
                 "tiles": [
                     {"label": "Modern",
                      "image": USER_CABINET_KITCHEN_RENOVATED,
                      "alt": "Renovated kitchen with flat matte cabinets"},
                     {"label": "Traditional",
                      "image": USER_CABINET_KITCHEN_FARMHOUSE,
                      "alt": "Farmhouse kitchen in white and natural wood"},
                     {"label": "Minimalist",
                      "image": USER_CABINET_CLOSET_WHITE_ISLAND,
                      "alt": "All-white walk-in closet with a centre island"},
                     {"label": "Scandinavian",
                      "image": USER_CABINET_KITCHEN_CREAM_OAK,
                      "alt": "Kitchen with cream uppers and oak lowers"},
                     {"label": "Mid-Century",
                      "image": USER_CABINET_VANITY_WOOD,
                      "alt": "Bathroom vanity in natural wood"},
                     # No industrial cabinet photo in the 22 — label-only.
                     {"label": "Industrial"},
                     {"label": "Coastal",
                      "image": USER_CABINET_FIREPLACE_BUILTIN_LIT,
                      "alt": "White built-ins around a lit fireplace"},
                     # No Japandi cabinet photo in the 22 — label-only.
                     {"label": "Japandi"},
                 ],
             }},
            {"id": "cabinet-colour", "label": "Cabinet Color", "tab": "template",
             "options": ["White", "Black", "Grey", "Beige", "Natural Wood", "Custom"],
             "default": "White"},
            # Additional Requirements (Dec 2026, competitor Template tab):
            # a notes textarea, appended to the composed prompt by JS.
            {"id": "cabinet-notes", "kind": "notes", "label": "Additional Requirements",
             "tab": "template",
             "placeholder": "e.g. Add floor-to-ceiling cabinets, extra drawers, open shelving, or gold cabinet handles."},
            # Custom-tab prompt chips + Enhance Prompt (Dec 2026,
            # competitor Custom tab). The chips insert their text into the
            # Describe box; Enhance composes the current picks into it
            # (local composition — no AI enhance service exists).
            {"id": "cabinet-chips", "kind": "chips", "label": "Quick changes",
             "tab": "custom",
             "options": ["Change cabinet color", "Change cabinet door style",
                         "Add more storage", "Overall cabinet style upgrade"],
             "enhance_template": "{cabinet-type} in {cabinet-style} style, {door-style} doors, {cabinet-colour} colour, {material} finish"},
        ],
        "selects": [
            {"id": "door-style", "label": "Door Style",
             "options": ["No Preference", "Shaker", "Flat panel", "Raised panel", "Beadboard", "Glass-front", "Louvered"]},
            {"id": "material", "label": "Material / Finish",
             # Matte first: the competitor's panel shows Matte selected.
             "options": ["Matte", "Natural Wood", "Painted Finish", "Glossy", "Textured"]},
            {"id": "ratio", "label": "Image ratio", "shared": True,
             # Auto first: the competitor's ratio picker shows Auto
             # selected. 21:9, 9:21, 2:3 added to match its ratio grid.
             "options": ["Auto", "16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "9:21", "2:3", "3:2"]},
            {"id": "count", "label": "Number of images", "options": ["1", "2", "3", "4"], "shared": True},
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            {"id": "model", "label": "Model", "options": ["Basic"], "shared": True},
        ],
        "modal": None,
        "example_images": [
            # Main pair first, then the finish-change pair — both are the
            # pairs a visitor sees in the sliders below.
            (USER_CABINET_VANITY_OAK, "Bathroom vanity in oak with a beige countertop", "Oak vanity"),
            (USER_CABINET_VANITY_WHITE2, "The same vanity in white with a marble top", "White vanity"),
            (USER_CABINET_VANITY_WHITE, "Bathroom vanity in white with a marble top and gold handles", "White vanity, gold handles"),
            (USER_CABINET_VANITY_WOOD, "The same vanity in natural wood with silver knobs", "Wood vanity"),
        ],
        "prompt_template": (
            "Design {cabinet-type} cabinets in {cabinet-style} style — "
            "{door-style} doors, {cabinet-colour} colour, {material} finish. "
            "Keep the existing walls, openings and room dimensions. Plan the storage "
            "— drawers, hanging space and shelves — not only the fronts."
        ),
        "photo_preset": ("interiors", "Furniture generator"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider: the
            # SAME bathroom vanity photographed twice — oak with a beige
            # top, then white with marble. This is the pair in the owner's
            # target screenshot (oak before, white after), so it is the
            # centrepiece in the preview box. The white-to-wood vanity
            # pair (1+2) moved to the first extra slider below.
            "before": USER_CABINET_VANITY_OAK,
            "after": USER_CABINET_VANITY_WHITE2,
            "before_alt": "Bathroom vanity in oak with a beige countertop and triple mirror",
            "after_alt": "The same vanity in white with a marble top",
        },
        # Ideas grid (Dec 2026 video flow): the six true pairs on this
        # page as mini-slider cards — the video's "AI Cabinet Design
        # Ideas for Different Spaces" grid. This REPLACES the old
        # extra_sliders full-width sliders (same six pairs: the main
        # slider + USER_CABINET_EXTRA_SLIDERS). No pair is invented:
        # every card is one of the six verified cabinet pairs.
        "ideas": {
            "title": "AI Cabinet Design Ideas for Different Spaces",
            "lead": (
                "See how new cabinets change real rooms — the same kitchen, "
                "vanity, closet and laundry, before and after. Every card "
                "below is a true before-and-after pair: same room, same "
                "viewpoint."
            ),
            "cards": [
                {
                    "title": "Modern Kitchen Cabinets",
                    "body": "A dated oak kitchen, renovated — flat matte cabinets and a white worktop, same room, same viewpoint.",
                    "before": USER_CABINET_KITCHEN_OLD,
                    "after": USER_CABINET_KITCHEN_RENOVATED,
                    "before_alt": "Dated oak kitchen with a white fridge, before renovation",
                    "after_alt": "The same kitchen renovated, flat matte cabinets and a white worktop",
                },
                {
                    "title": "Bathroom Vanity Cabinet Ideas",
                    "body": "The same bathroom vanity in oak with a beige top, then in white with a marble top.",
                    "before": USER_CABINET_VANITY_OAK,
                    "after": USER_CABINET_VANITY_WHITE2,
                    "before_alt": "Bathroom vanity in oak with a beige countertop and triple mirror",
                    "after_alt": "The same vanity in white with a marble top",
                },
                {
                    "title": "Walk-in Closet Storage Ideas",
                    "body": "Wire shelves first, then built-in white and wood wardrobes with a centre island — through the same doorway.",
                    "before": USER_CABINET_CLOSET_WIRE,
                    "after": USER_CABINET_CLOSET_BUILTIN,
                    "before_alt": "Walk-in closet with wire shelving and clothes on hangers",
                    "after_alt": "The same closet renovated into built-in white and wood wardrobes with a centre island",
                },
                {
                    "title": "Built-in Storage Cabinets",
                    "body": "A bare fireplace wall, then floor-to-ceiling bookshelves and cabinets around the fire — same chair, same rug.",
                    "before": USER_CABINET_FIREPLACE_WALL_BEFORE,
                    "after": USER_CABINET_FIREPLACE_BUILTIN,
                    "before_alt": "Bare living-room wall with a fireplace, one chair and a lamp",
                    "after_alt": "The same wall with built-in white bookshelves and cabinets around the fireplace",
                },
                {
                    "title": "Custom Storage Cabinet Ideas",
                    "body": "Bare wire shelves in the laundry room, then built-in mudroom cabinets with a bench, baskets and shoe cubbies.",
                    "before": USER_CABINET_LAUNDRY_WIRE,
                    "after": USER_CABINET_LAUNDRY_BUILTIN,
                    "before_alt": "Laundry room with bare wire shelves and storage bins",
                    "after_alt": "The same laundry room renovated into built-in white and wood mudroom cabinets with a bench, baskets and shoe cubbies",
                },
                {
                    "title": "Vanity Finishes, White to Wood",
                    "body": "One vanity, two finishes — white with a marble top and gold handles, then natural wood with silver knobs.",
                    "before": USER_CABINET_VANITY_WHITE,
                    "after": USER_CABINET_VANITY_WOOD,
                    "before_alt": "Bathroom vanity in white with a marble top and gold handles",
                    "after_alt": "The same vanity in natural wood with silver knobs",
                },
            ],
        },
        # Customize grid (Dec 2026 video flow): the video's "Customize
        # Your AI Cabinet Design" six cards — our own words, same six
        # ideas. Icons are single text glyphs (not emoji) in a green
        # square (see .customize-icon in tools-v1.css).
        "customize": {
            "title": "Customize Your AI Cabinet Design",
            "lead": (
                "Create custom cabinet designs by choosing a space type, "
                "exploring different design styles, and adjusting cabinet "
                "doors, colours, and finishes to match your preferences."
            ),
            "items": [
                {"icon": "⌂", "title": "Design Cabinets for Different Spaces",
                 "body": "Kitchens, bathrooms, walk-in closets and built-in storage all start from the same panel — pick the space type and the cabinet ideas follow your room, not a showroom."},
                {"icon": "◐", "title": "Explore Different Cabinet Styles",
                 "body": "Modern, contemporary, minimalist, traditional, farmhouse, Scandinavian, industrial and rustic — try the styles on your own photo and see which one actually fits."},
                {"icon": "▤", "title": "Choose Your Cabinet Door Style",
                 "body": "Shaker, Flat panel, Raised panel, Beadboard, Glass-front or Louvered — pick a door style, or leave it open and let the concept suggest one."},
                {"icon": "●", "title": "Customize Cabinet Colors",
                 "body": "White, black, grey, beige and natural wood, or a colour of your own — compare them on the same photo before you commit to one."},
                {"icon": "▦", "title": "Explore Cabinet Materials and Finishes",
                 "body": "Natural wood, painted finishes, matte, gloss and textured surfaces — the finish changes the whole look, so compare it on your room first."},
                {"icon": "✦", "title": "Visualize Your AI Cabinet Design",
                 "body": "Upload a room photo, set the style, door, colour and finish, and add any extra requirements — the concept shows the result before you order anything."},
            ],
        },
        "media": None,
        "capabilities": {
            "title": "What the cabinet tool does",
            "eyebrow": "CABINET TOOL",
            "headline": "See new <span class=\"cap-red\">cabinets</span> in your room before you buy",
            "items": [
                ("See cabinets in your own room",
                 "Start from a photo of your kitchen, bathroom or bedroom, so the cabinets are judged against your actual walls, light and floor."),
                ("Try colour and finish first",
                 "Switch between white, wood, grey and gloss finishes and compare them side by side before you pay a carpenter or a showroom."),
                ("Plan the storage, not just the look",
                 "Choose the cabinet type — kitchen, vanity, wardrobe, closet — and think about drawers, hanging space and shelves, not only the fronts."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real cabinet photo per row (Dec 2026, alternating
            # image+text rows): row 1 the cream-and-oak kitchen — cabinets
            # judged against the room's actual walls, light and floor;
            # row 2 the white kitchen with an island — the white finish
            # from the row's own white/wood/grey/gloss list; row 3 the
            # white-and-wood mudroom built-ins — bench, baskets, shoe
            # cubbies and drawers, the storage planning the row is about.
            # NO row image is the page hero or a main-slider image: the
            # oak vanity was the slider's before-half, so it was replaced
            # (26 Dec 2026). All three rows also appear in small explore
            # cards / ideas sliders elsewhere on the page — flagged in the
            # batch report, since all 22 cabinet images are used on the
            # page and no fully-unused cabinet image exists. Full image,
            # natural aspect.
            "images": [
                (USER_CABINET_KITCHEN_CREAM_OAK,
                 "Cream and oak kitchen with a wood worktop, sink and window",
                 ""),
                (USER_CABINET_KITCHEN_WHITE_ISLAND,
                 "A white kitchen with an island, white cabinets and a marble top",
                 ""),
                (USER_CABINET_LAUNDRY_BUILTIN,
                 "White and wood mudroom built-ins with a bench, baskets, shoe cubbies and drawers",
                 ""),
            ],
            "bullets": [
                ["Start from a photo of your kitchen, bathroom or bedroom",
                 "judged against your actual walls, light and floor"],
                ["White, wood, grey and gloss finishes",
                 "Compare them side by side",
                 "Before you pay a carpenter or a showroom"],
                ["Kitchen, vanity, wardrobe, closet",
                 "Drawers, hanging space and shelves",
                 "Not only the fronts"],
            ],
            "icons": ["scan", "palette", "storage"],
        },
        "why": {
            "title": "Why plan cabinets here",
            "items": [
                ("Free, no account",
                 "Try cabinet ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure twice, order once",
                 "The concept is a starting point — always check the real wall length, door swing and appliance sizes before ordering."),
                ("Every room, one panel",
                 "Kitchen, bathroom, bedroom and living room storage all use the same panel, so you can compare finishes across rooms."),
                ("Keep the services in mind",
                 "Sinks, hobs and sockets decide where cabinets can go. The tool shows the look; your plumber and electrician confirm the layout."),
                ("Compare, don't guess",
                 "The sliders on this page compare the same room twice, so the finish change is obvious and the room never jumps."),
                ("Part of the whole house",
                 "When the cabinets work, open the same brief in the AI House Designer and see them in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload a photo",
                 "Photograph the wall where the cabinets will go, in daylight, straight on. Or choose an example image to try the panel."),
                ("Choose type, colour and finish",
                 "Pick the cabinet type, door style, colour and material, then set the image ratio and how many versions to compare."),
                ("Generate and compare",
                 "Press Generate to see the worked example, then take the measurements to your carpenter or showroom."),
            ],
        },
        # Cabinet idea cards (owner-supplied photos, 24 Dec 2026 — three
        # batches, 22 images). The list is data-driven: append a card
        # here to add another idea — no template change needed. The
        # wood-vanity card reuses the first extra slider's after image on
        # purpose: it shows the finished design from that finish-change
        # pair. Every other card uses a file that appears nowhere else
        # on the site.
        "explore": {
            "title": "Cabinet ideas to start from",
            "cards": [
                ("Modern kitchen cabinets",
                 "Flat fronts, slim handles and a light worktop.",
                 USER_CABINET_KITCHEN_MODERN, "/use/ai-kitchen-design"),
                ("Bathroom vanity cabinet ideas",
                 "One basin or two, with drawers that actually close.",
                 USER_CABINET_VANITY_WOOD, "/use/ai-bathroom-design"),
                ("Walk-in closet storage ideas",
                 "Open shelves, hanging rails and drawers in one run.",
                 USER_CABINET_CLOSET_WALKIN, "/use/ai-closet-design"),
                ("Farmhouse kitchen cabinet ideas",
                 "White and natural wood, a farmhouse sink and a brass tap.",
                 USER_CABINET_KITCHEN_FARMHOUSE, "/use/ai-kitchen-design"),
                ("Built-in storage solutions",
                 "Shelving and cabinets built around the fireplace wall.",
                 USER_CABINET_BUILTIN_FIREPLACE, "/features/tools/furniture-generator"),
                ("Custom storage ideas",
                 "Dark wood cabinets, deep drawers and a double sink.",
                 USER_CABINET_KITCHEN_DARKWOOD, "/features/interior-design"),
                ("Cream and oak kitchen cabinets",
                 "Cream uppers, oak lowers and a wood worktop.",
                 USER_CABINET_KITCHEN_CREAM_OAK, "/use/ai-kitchen-design"),
                ("White kitchen with an island",
                 "White cabinets, a marble island top and brass knobs.",
                 USER_CABINET_KITCHEN_WHITE_ISLAND, "/use/ai-kitchen-design"),
                ("White marble vanity ideas",
                 "A marble top, gold tap and a black-framed mirror.",
                 USER_CABINET_VANITY_GOLD, "/use/ai-bathroom-design"),
                ("White walk-in closet with an island",
                 "Floor-to-ceiling wardrobes around a centre island.",
                 USER_CABINET_CLOSET_WHITE_ISLAND, "/use/ai-closet-design"),
                ("Built-in bookshelves by the fire",
                 "White built-ins around a lit fireplace, a different room from the pair above.",
                 USER_CABINET_FIREPLACE_BUILTIN_LIT, "/features/tools/furniture-generator"),
            ],
        },
        "faq": [
            ("Is the AI cabinet design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Can I use it for a kitchen and a bathroom?",
             "Yes — pick the cabinet type in the panel. Kitchen cabinets, bathroom vanities, wardrobes, walk-in closets, built-in storage and TV units all use the same workflow."),
            ("Will the cabinets fit my wall?",
             "The concept does not measure your wall. Measure the length, height, door swings and the position of sinks, hobs and sockets, and check the concept against those numbers before ordering."),
            ("What photo works best?",
             "A straight-on photo of the wall in daylight, with the floor visible at the bottom. Avoid wide-angle distortion and photos taken at an angle."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see new cabinets in your room?",
            "body": "Upload a photo, pick a colour and finish, and compare the look — free, no login.",
            "button": "Try Cabinet Design now",
        },
        "studio_link": None,
    },
    "/features/tools/furniture-replacement": {
        # Own headline (not the competitor's): same promise, our own words.
        "hero_title": "Swap the furniture, keep the room",
        "hero_lead": (
            "Upload a photo of your room, say which furniture to replace, "
            "and see the same room with new furniture in its place — free, "
            "no login."
        ),
        "hero_image": USER_FURNITURE_LIVING_NEW,
        "hero_alt": "The same living room with new furniture — light grey leather sofa, wood coffee table and light wood TV unit",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Replace your furniture",
        "tool_switcher": TOOL_SWITCHER_ALL,
        "result_pill": "AI-Generated Result",
        "tabs": None,
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        "groups": [
            {"id": "room-type", "label": "Room type",
             "options": ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Office", "Dining Room"],
             "default": "Living Room"},
            {"id": "furniture-to-replace", "label": "Furniture to replace",
             "options": ["Sofa", "Armchairs", "Bed", "Dining Table", "Coffee Table", "TV Unit", "Kitchen Cabinets", "All Furniture"],
             "default": "Sofa"},
            {"id": "replacement-style", "label": "Replacement style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # Main pair first, then the coffered pair — both are the
            # pairs a visitor sees in the sliders below.
            (USER_FURNITURE_LIVING_OLD, "Living room with old olive sofas, a round wooden coffee table and a dark wood TV unit", "Old living-room furniture"),
            (USER_FURNITURE_LIVING_NEW, "The same living room with a new grey leather sofa, wood coffee table and light wood TV unit", "New living-room furniture"),
            (USER_FURNITURE_COFFERED_OLD, "Coffered-ceiling room with a dark grey sofa and green leather chairs", "Old coffered-room furniture"),
            (USER_FURNITURE_COFFERED_NEW, "The same room with a cream sofa and tan leather chairs", "New coffered-room furniture"),
        ],
        "prompt_template": (
            "Replace the {furniture-to-replace} in this {room-type} with new "
            "furniture in {replacement-style} style. Keep the existing walls, "
            "windows, doors and room dimensions — change only the furniture."
        ),
        "photo_preset": ("interiors", "Furniture replacement"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME living room photographed twice — old olive
            # sofas, then new grey leather. Both sides are furnished:
            # Before is the old furniture, After is the new set in the
            # same position. This is the centrepiece in the preview box.
            "before": USER_FURNITURE_LIVING_OLD,
            "after": USER_FURNITURE_LIVING_NEW,
            "before_alt": "Living room with old olive patterned sofas, a round wooden coffee table and a dark wood TV unit",
            "after_alt": "The same living room with a new light grey leather sofa, wood coffee table and light wood TV unit",
            "wood_tint": False,
        },
        # More true pairs below the workbench, rendered by the template's
        # extra_sliders section. Append to USER_FURNITURE_EXTRA_SLIDERS
        # to add another pair — no template change needed.
        "extra_sliders": USER_FURNITURE_EXTRA_SLIDERS,
        "media": None,
        "capabilities": {
            "title": "What the furniture tool does",
            "eyebrow": "FURNITURE TOOL",
            "headline": "Swap the <span class=\"cap-red\">furniture</span>, keep the room",
            "items": [
                ("Replaces furniture, not the room",
                 "The walls, floor, windows and doors stay exactly where they are. Only the furniture you name changes, so the result is still recognisably your room."),
                ("Compares old and new side by side",
                 "The before-and-after slider puts the old furniture next to the new set, so you can judge the change before buying anything."),
                ("Works for any room",
                 "Living room, bedroom, kitchen, bathroom, office or dining room — pick the room type and the furniture to replace, and the same panel handles each one."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real furniture photo per row (Dec 2026, alternating
            # image+text rows): row 1 the refurnished fireplace room —
            # same stone fireplace and shelves, new chairs; row 2 the
            # refurnished kitchen in natural wood — the new set to judge
            # before buying; row 3 the refurnished bedroom in navy velvet
            # — the same panel in a different room. NO row image is the
            # page hero or a main-slider image: the living-room pair is
            # the main slider. All three rows are also the after-half of
            # their own extra slider below the workbench — flagged in the
            # batch report. Full image, natural aspect.
            "images": [
                (USER_FURNITURE_FIREPLACE_NEW,
                 "The same room with a brown leather armchair, a beige armchair and a dark wood coffee table",
                 ""),
                (USER_FURNITURE_KITCHEN_WOOD,
                 "The same kitchen with natural wood cabinets, a white countertop and hanging pans",
                 ""),
                (USER_FURNITURE_BEDROOM_NEW,
                 "The same bedroom with a navy velvet upholstered bed, navy bedding, dark blue curtains and a brass nightstand",
                 ""),
            ],
            "bullets": [
                ["The walls, floor, windows and doors stay exactly where they are",
                 "Only the furniture you name changes",
                 "so the result is still recognisably your room"],
                ["The before-and-after slider",
                 "puts the old furniture next to the new set",
                 "so you can judge the change before buying anything"],
                ["Living room, bedroom, kitchen, bathroom, office or dining room",
                 "pick the room type and the furniture to replace",
                 "and the same panel handles each one"],
            ],
            "icons": ["sparkle", "scan", "storage"],
        },
        "why": {
            "title": "Why replace furniture here",
            "items": [
                ("Free, no account",
                 "Try new furniture without signing up or paying. The panel above works on the example photos right now."),
                ("See it before you buy it",
                 "A new sofa or bed is a big purchase. Seeing it in your own room first beats guessing from a showroom photo."),
                ("Keep the layout that works",
                 "The new furniture goes in the same position as the old, so door routes and walking space stay as they are."),
                ("Every room, one panel",
                 "Sofa, bed, dining table, TV unit or kitchen cabinets — the same panel swaps each one, so you can compare styles across rooms."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the old furniture next to the new set, so a bad swap is obvious before you commit."),
                ("Part of the whole house",
                 "When the room works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Pick what to replace",
                 "Choose the room type, the furniture to replace and the style for the new set."),
                ("Generate and download",
                 "Press Generate to see the concept for your photo, then take the brief to the designer or download the concept."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Restyle the whole room, not just the furniture.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan cabinets and storage to match the new furniture.",
                 "img/tools/interior-kitchen-contemporary.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Clear the furniture out of a room photo and see the empty space first.",
                 "img/tools/interior-living-room-grey-sofa.jpg", "/features/declutter-empty-room"),
                ("AI Virtual Tour",
                 "Turn the refurnished room into a short walkthrough video.",
                 "img/collections/village-house-design.webp", "/features/image-to-video"),
            ],
        },
        "faq": [
            ("Is the AI furniture replacement tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("What furniture can it replace?",
             "Sofas, armchairs, beds, dining tables, coffee tables, TV units and kitchen cabinets — pick the piece in the panel, or choose All Furniture to swap the whole set."),
            ("Will the new furniture fit my room?",
             "The concept puts the new furniture in the same position as the old, but it does not measure your room. Check the real width, depth and doorway clearances before ordering."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What photo works best?",
             "A straight-on photo of the room in daylight, with the furniture to replace fully in frame. Avoid wide-angle distortion and photos taken at an angle."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see new furniture in your room?",
            "body": "Upload a photo and swap the furniture — free, no login.",
            "button": "Try Furniture Replacement now",
        },
        "studio_link": None,
    },
    "/features/tools/furniture-generator": {
        # Own headline (not the competitor's): same promise, our own words.
        "hero_title": "Generate furniture made for your room",
        "hero_lead": (
            "Upload a photo of an empty room, pick a piece and a style, "
            "and see the room furnished with a concept made for that "
            "space — free, no login."
        ),
        "hero_image": USER_GENERATOR_ROOM_FURNISHED,
        "hero_alt": "The same living room furnished with burnt-orange sofas, a round wood coffee table and a bookshelf",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Generate your furniture",
        "tool_switcher": TOOL_SWITCHER_ALL,
        "result_pill": "AI-Generated Result",
        "tabs": None,
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        "groups": [
            {"id": "room-type", "label": "Room type",
             "options": ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Office", "Dining Room"],
             "default": "Living Room"},
            {"id": "piece", "label": "Piece to generate",
             "options": ["Sofa", "Armchair", "Dining Set", "Bed", "Coffee Table", "Media Console", "Office Chair", "Full Room Set"],
             "default": "Sofa"},
            {"id": "furniture-style", "label": "Furniture style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # The one true pair on this page: the empty room, then the
            # same room furnished. The modal offers the pair first.
            (USER_GENERATOR_ROOM_EMPTY, "Empty living room with a gold ring chandelier, beige curtains and a TV", "Empty living room"),
            (USER_GENERATOR_ROOM_FURNISHED, "The same living room furnished with burnt-orange sofas and a round wood coffee table", "Furnished living room"),
        ],
        "prompt_template": (
            "Generate a new {piece} in {furniture-style} style for this "
            "{room-type}. Keep the existing walls, windows, doors and room "
            "dimensions — furnish the empty room to fit the space."
        ),
        "photo_preset": ("interiors", "Furniture generator"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME living room photographed twice — empty, then
            # furnished with burnt-orange sofas. Direction is
            # empty -> furnished: this tool GENERATES furniture into
            # an empty room. This is the centrepiece in the preview box.
            "before": USER_GENERATOR_ROOM_EMPTY,
            "after": USER_GENERATOR_ROOM_FURNISHED,
            "before_alt": "Empty living room with a gold ring chandelier, beige curtains, a big window and a TV",
            "after_alt": "The same living room furnished with burnt-orange sofas, a round wood coffee table, art and a bookshelf",
            "wood_tint": False,
        },
        # No extra_sliders: exactly one true pair exists for this
        # section. The 14 single concept images are NOT pairs — they
        # go in the "styles" gallery below, never in a slider.
        "media": None,
        "capabilities": {
            "title": "What the furniture generator does",
            "eyebrow": "FURNITURE GENERATOR",
            "headline": "Generate <span class=\"cap-red\">furniture</span> made for your room",
            "items": [
                ("Generates furniture, not a filter",
                 "The tool designs a new piece for your room — shape, material and size — instead of recolouring a photo you already have."),
                ("Furnishes an empty room",
                 "Start from the bare room and see it with a sofa, chairs and a table in place, so the layout is decided before anything is bought."),
                ("Keeps the room itself",
                 "The walls, floor, windows and doors stay exactly where they are. Only the furniture is new, so the result is still recognisably your room."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real furniture-generator photo per row (Dec 2026,
            # alternating image+text rows): row 1 the cream bouclé
            # curved sofa with travertine table — a new piece
            # designed, shape and material; row 2 the beige linen
            # sofa in a bright living room — a furnished room, sofa
            # and coffee table in place (NOT the furnished-room hero/
            # slider image: one image, one place — the hero image
            # stays out of the rows); row 3 the Japandi bedroom —
            # light wood platform bed, tatami mats, paper lantern,
            # walls, windows and floor all intact, only the furniture
            # is new. Three DIFFERENT concept images, one per row.
            # Each also appears as a small tile in the page's own
            # "Furniture concepts to try" gallery below — flagged, not
            # hidden: no generator image exists outside that gallery,
            # the hero and the slider. Full image, natural aspect.
            # Bullets drawn only from each row's own copy; no new
            # words. No captions (no figcaption in competitor rows).
            "images": [
                (USER_GENERATOR_SOFA_BOUCLE,
                 "Cream bouclé curved sofa with a travertine coffee table",
                 ""),
                (USER_GENERATOR_SOFA_BEIGE,
                 "Beige linen sofa in a bright living room with a round wood coffee table",
                 ""),
                (USER_GENERATOR_BEDROOM_JAPANDI,
                 "Japandi bedroom with a light wood platform bed, tatami mats and a paper lantern",
                 ""),
            ],
            "bullets": [
                ["Shape, material and size",
                 "Designs a new piece for your room",
                 "Instead of recolouring a photo you already have"],
                ["Sofa, chairs and a table in place",
                 "Start from the bare room",
                 "The layout is decided before anything is bought"],
                ["Walls, floor, windows and doors stay exactly where they are",
                 "Only the furniture is new",
                 "Still recognisably your room"],
            ],
            "icons": ["sparkle", "palette", "scan"],
        },
        "why": {
            "title": "Why generate furniture here",
            "items": [
                ("Free, no account",
                 "Try a piece without signing up or paying. The panel above works on the example photos right now."),
                ("See it before you buy it",
                 "A new sofa or dining set is a big purchase. Seeing it in your own room first beats guessing from a showroom photo."),
                ("Made for your room, not a catalogue",
                 "The concept is generated for the room you upload — its size, light and openings — instead of pasted from a catalogue shot."),
                ("Every room, one panel",
                 "Sofa, bed, dining set, media console or a full room set — the same panel generates each one, so you can compare styles across rooms."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the empty room next to the furnished concept, so a bad fit is obvious before you commit."),
                ("Part of the whole house",
                 "When the room works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Pick a piece and a style",
                 "Choose the furniture to generate and the style for it — the panel keeps the room's walls, windows and doors as they are."),
                ("Generate and download",
                 "Press Generate to see the concept for your photo, then take the brief to the designer or download the concept."),
            ],
        },
        # Furniture concepts gallery — a plain data list
        # (USER_GENERATOR_CONCEPTS), so later owner images slot in by
        # appending a tuple. No count is promised in the copy: the
        # gallery grows as the owner sends more images.
        "styles": {
            "title": "Furniture concepts to try",
            "tiles": list(USER_GENERATOR_CONCEPTS),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Restyle the whole room, not just the furniture.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan cabinets and storage to match the new furniture.",
                 "img/tools/interior-kitchen-contemporary.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Clear the furniture out of a room photo and see the empty space first.",
                 "img/tools/interior-living-room-grey-sofa.jpg", "/features/declutter-empty-room"),
                ("AI Furniture Replacement",
                 "Swap the furniture you already have for a new set.",
                 "img/tools/interior-kitchen-navy-lower.jpg", "/features/tools/furniture-replacement"),
            ],
        },
        "faq": [
            ("Is the AI furniture generator free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("What furniture can it generate?",
             "Sofas, armchairs, dining sets, beds, coffee tables, media consoles and office chairs — pick the piece in the panel, or choose Full Room Set to furnish the whole room at once."),
            ("Does it work on a furnished room too?",
             "It works best on an empty room, where the layout is a blank slate. To change furniture that is already there, use AI Furniture Replacement instead."),
            ("Will the generated furniture fit my room?",
             "The concept is drawn for the room in your photo, but it does not measure it. Check the real width, depth and doorway clearances before ordering."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What photo works best?",
             "A straight-on photo of the empty room in daylight, with the floor and the far wall fully in frame. Avoid wide-angle distortion and photos taken at an angle."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to furnish your empty room?",
            "body": "Upload a photo, pick a piece and a style, and see the concept — free, no login.",
            "button": "Try Furniture Generator now",
        },
        # The studio flagship for this tool lives at
        # /ai-furniture-generator; the panel links out to it.
        "studio_link": "/ai-furniture-generator",
    },
    "/features/tools/furniture-visualizer": {
        # Own headline (not the competitor's): same promise, our own words.
        # Dec 2026 hero fix: the hero H1 carries the one red keyword
        # ("furniture", as in the capabilities headline below). Rendered
        # |safe in site_section.html; app.py strips tags for <title>.
        "hero_title": "See <span class=\"cap-red\">furniture</span> in your room before you buy it",
        "hero_lead": (
            "Upload a photo of your room, pick the furniture to stage and "
            "a style, and see the pieces placed in your own space — free, "
            "no login."
        ),
        "hero_image": USER_VISUALIZER_ROOM_FURNISHED,
        "hero_alt": "The same living room furnished with a green sofa, an oval wood coffee table and a tan leather chair",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Visualize your furniture",
        "tabs": None,
        # Tool switcher (target screenshot): a dropdown at the top of the
        # panel listing the site's furniture/interior tools; picking one
        # navigates to that tool's page (tools-v1.js [data-tool-switcher]).
        "tool_switcher": TOOL_SWITCHER_ALL,
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP.",
        },
        # Second upload box (target screenshot): "Upload furniture images"
        # — up to 6 furniture images. The 4 singles below are the example
        # furniture images shown in that box; the file input is a real
        # multiple-image input attached to the same form.
        "furniture_upload": {
            "label": "Upload furniture images",
            "hint": "Upload up to 6 furniture images.",
            "examples": list(USER_VISUALIZER_EXAMPLES),
        },
        "groups": [
            # Mode toggle (target screenshot): Creative / Precise. First
            # group so it sits near the top of the panel. It feeds the
            # prompt as ({mode}) — the group id resolves directly in
            # both the server render and tools-v1.js.
            {"id": "mode", "label": "", "options": ["Creative Mode", "Precise Mode"], "default": "Creative Mode"},
            {"id": "room-type", "label": "Room type",
             "options": ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Office", "Dining Room"],
             "default": "Living Room"},
            {"id": "piece", "label": "Furniture to stage",
             "options": ["Sofa", "Armchair", "Coffee Table", "Dining Set", "Bed", "Media Console", "Office Chair", "Full Room Set"],
             "default": "Sofa"},
            {"id": "furniture-style", "label": "Furniture style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # The one true pair on this page: the empty room, then the
            # same room furnished. The modal offers the pair first.
            (USER_VISUALIZER_ROOM_EMPTY, "Empty living room with a big black-frame window, a plant and a rug", "Empty living room"),
            (USER_VISUALIZER_ROOM_FURNISHED, "The same living room furnished with a green sofa, an oval wood coffee table and a tan leather chair", "Furnished living room"),
        ],
        "prompt_template": (
            "Stage this {room-type} with a new {piece} in {furniture-style} style ({mode}). "
            "Keep the existing walls, windows, doors and room dimensions — "
            "place the furniture to fit the space."
        ),
        "photo_preset": ("interiors", "Furniture visualizer"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME living room photographed twice — empty, then
            # furnished with a green sofa, an oval wood coffee table and
            # a tan leather chair. Direction is empty -> furnished:
            # this tool VISUALIZES furniture in an empty room. This is
            # the centrepiece in the preview box.
            "before": USER_VISUALIZER_ROOM_EMPTY,
            "after": USER_VISUALIZER_ROOM_FURNISHED,
            "before_alt": "Empty living room with white walls, a big black-frame window, a plant and a rug",
            "after_alt": "The same living room furnished with a green sofa, an oval wood coffee table and a tan leather chair",
            "wood_tint": False,
        },
        # No extra_sliders: exactly one true pair exists for this
        # section. The 4 single room visuals are NOT pairs — they go
        # in the "styles" gallery below, never in a slider.
        # Result pill (target screenshot): "AI-Generated Result" above
        # the preview slider. Gold, as in the screenshot — the one
        # accent the target keeps; the Generate button stays green.
        "result_pill": "AI-Generated Result",
        "media": None,
        "capabilities": {
            "title": "What the furniture visualizer does",
            "eyebrow": "FURNITURE VISUALIZER",
            "headline": "See <span class=\"cap-red\">furniture</span> in your room before you buy it",
            "items": [
                ("Places furniture in your room",
                 "The tool stages the pieces you pick inside your own photo, so you see the sofa or chair where it would actually stand."),
                ("Try a piece before you buy it",
                 "A new sofa or chair is a big purchase. Seeing it in your room first beats guessing from a showroom photo."),
                ("Keeps the room itself",
                 "The walls, floor, windows and doors stay exactly where they are. Only the furniture is staged, so the result is still recognisably your room."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real furniture photo per row (Dec 2026, alternating
            # image+text rows): row 1 the green-sofa living room — sofa,
            # bouclé chair and rust chair staged in place by the grid
            # window; row 2 the tan leather chair inside its dashed
            # selection box — the one piece to try before buying; row 3 the
            # staged room with its product strip — green sofa, rust
            # armchair and round wood table, the room itself unchanged. NO
            # row image is the page hero or a main-slider image: the
            # empty / furnished pair is the slider. All three rows also
            # appear as small tiles in the furniture-looks gallery below
            # the workbench — flagged in the batch report. Full image,
            # natural aspect.
            "images": [
                (USER_VISUALIZER_LIVING_GREEN,
                 "Living room with a green sofa, cream bouclé chair and rust chair by a grid window",
                 ""),
                (USER_VISUALIZER_SELECT_CHAIR,
                 "Living room with a tan leather chair inside a dashed selection box, ready to replace",
                 ""),
                (USER_VISUALIZER_LIVING_PRODUCTS,
                 "Living room with a green sofa, rust armchair and round wood coffee table, with a product strip of the three pieces",
                 ""),
            ],
            "bullets": [
                ["The tool stages the pieces you pick inside your own photo",
                 "so you see the sofa or chair",
                 "where it would actually stand"],
                ["A new sofa or chair is a big purchase",
                 "Seeing it in your room first",
                 "beats guessing from a showroom photo"],
                ["The walls, floor, windows and doors stay exactly where they are",
                 "Only the furniture is staged",
                 "so the result is still recognisably your room"],
            ],
            "icons": ["scan", "sparkle", "storage"],
        },
        "why": {
            "title": "Why visualize furniture here",
            "items": [
                ("Free, no account",
                 "Try a piece without signing up or paying. The panel above works on the example photos right now."),
                ("See it before you buy it",
                 "A new sofa or dining set is a big purchase. Seeing it in your own room first beats guessing from a showroom photo."),
                ("Made for your room, not a catalogue",
                 "The staging is drawn for the room you upload — its size, light and openings — instead of pasted from a catalogue shot."),
                ("Every room, one panel",
                 "Sofa, chair, coffee table, bed or a full room set — the same panel stages each one, so you can compare pieces across rooms."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the empty room next to the staged concept, so a bad fit is obvious before you commit."),
                ("Part of the whole house",
                 "When the room works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Pick the furniture and a style",
                 "Choose the piece to stage and the style for it — the panel keeps the room's walls, windows and doors as they are."),
                ("Generate and download",
                 "Press Generate to see the concept for your photo, then take the brief to the designer or download the concept."),
            ],
        },
        # Furniture looks gallery — a plain data list
        # (USER_VISUALIZER_EXAMPLES), so later owner images slot in by
        # appending a tuple. No count is promised in the copy: the
        # gallery grows as the owner sends more images.
        "styles": {
            "title": "Furniture looks to try",
            "tiles": list(USER_VISUALIZER_EXAMPLES),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Restyle the whole room, not just the furniture.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/interior-design"),
                ("AI Furniture Generator",
                 "Generate a new piece made for your room.",
                 "img/tools/interior-kitchen-contemporary.jpg", "/features/tools/furniture-generator"),
                ("AI Furniture Replacement",
                 "Swap the furniture you already have for a new set.",
                 "img/tools/interior-kitchen-navy-lower.jpg", "/features/tools/furniture-replacement"),
                ("AI Room Cleaner",
                 "Clear the furniture out of a room photo and see the empty space first.",
                 "img/tools/interior-living-room-grey-sofa.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI furniture visualizer free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("What furniture can it stage?",
             "Sofas, armchairs, coffee tables, dining sets, beds, media consoles and office chairs — pick the piece in the panel, or choose Full Room Set to stage the whole room at once."),
            ("Does it work on a furnished room too?",
             "It works best on an empty room, where the layout is a blank slate. To change furniture that is already there, use AI Furniture Replacement instead."),
            ("Will the staged furniture fit my room?",
             "The concept is drawn for the room in your photo, but it does not measure it. Check the real width, depth and doorway clearances before ordering."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What photo works best?",
             "A straight-on photo of the empty room in daylight, with the floor and the far wall fully in frame. Avoid wide-angle distortion and photos taken at an angle."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see furniture in your room?",
            "body": "Upload a photo, pick a piece and a style, and see the concept — free, no login.",
            "button": "Try Furniture Visualizer now",
        },
        # No studio flagship for this tool (no /ai-furniture-visualizer
        # page exists), so no studio_link — unlike the generator page.
    },
    "/features/material-color-swap": {
        # Own headline (not the competitor's): same promise, our own words.
        "hero_title": "See your room in a new colour before you paint",
        "hero_lead": (
            "Upload a photo of your room, pick a paint colour and a finish, "
            "and preview the new walls side by side with the original — free, "
            "no login."
        ),
        "hero_image": USER_PAINT_LIVING_SAGE,
        "hero_alt": "The same living room and kitchen with the main wall painted sage green",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Visualize your paint colour",
        "tabs": None,
        # Tool switcher (target screenshot): a dropdown at the top of the
        # panel listing the site's paint/interior tools; picking one
        # navigates to that tool's page (tools-v1.js [data-tool-switcher]).
        "tool_switcher": TOOL_SWITCHER_ALL,
        "upload": {
            "label": "Upload your room image",
            "hint": "Click to upload or drag and drop. JPG, PNG or WebP.",
        },
        # Reference upload (target screenshot): "Upload a reference image
        # — Use a color palette you like". A real single-image input on
        # the same form; the backend takes images only, so the hint does
        # not promise PDFs or a size limit the form cannot keep.
        "reference_upload": {
            "label": "Upload a reference image",
            "hint": "Use a color palette you like.",
        },
        "groups": [
            # Select Area (target screenshot): Custom / All / Wall /
            # Ceiling / Floor. Renders as a pill row via wb_group.
            {"id": "area", "label": "Select Area",
             "options": ["Custom", "All", "Wall", "Ceiling", "Floor"], "default": "All"},
            # Color Style (target screenshot): six image tiles. The
            # options carry an "image" so the template renders tiles
            # instead of text pills (see wb_group in site_section.html).
            # Default Fresh Nature matches the main slider's sage After.
            {"id": "color-style", "label": "Color Style",
             "options": list(USER_PAINT_COLOR_STYLES), "default": "Fresh Nature", "tiles": True},
            {"id": "room-type", "label": "Room type",
             "options": ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Dining Room"],
             "default": "Living Room"},
            {"id": "finish", "label": "Finish",
             "options": ["Matte", "Eggshell", "Satin", "Gloss"], "default": "Matte"},
        ],
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # The one true pair on this page: the white-wall room, then
            # the same room with the wall sage green. The modal offers
            # the pair first.
            (USER_PAINT_LIVING_WHITE, "Living room and kitchen with white walls, a cream sectional and a wood kitchen", "White-wall living room and kitchen"),
            (USER_PAINT_LIVING_SAGE, "The same living room and kitchen with the main wall painted sage green", "Sage green living room and kitchen"),
        ],
        "prompt_template": (
            "Repaint the walls of this {room-type} in {color-style} style "
            "({area}, {finish} finish). Keep the existing furniture, windows, "
            "doors, floor and room dimensions — change only the wall colour."
        ),
        "photo_preset": ("interiors", "Interior paint"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME living room + kitchen photographed twice — white
            # walls, then the main wall sage green. Direction is
            # white -> coloured: this tool APPLIES paint to white walls
            # (the reverse of the cleaner page). This is the centrepiece
            # in the preview box, and it is the exact pair in the
            # target screenshot's main before/after.
            "before": USER_PAINT_LIVING_WHITE,
            "after": USER_PAINT_LIVING_SAGE,
            "before_alt": "Living room and kitchen with white walls, a cream sectional and a wood kitchen",
            "after_alt": "The same living room and kitchen with the main wall painted sage green",
            "wood_tint": False,
        },
        # Second slider: the vaulted room, white -> pale blue, with the
        # other four colour variants as a picker strip under it (see
        # USER_PAINT_EXTRA_SLIDERS). The shared before (7) appears in
        # exactly one slider; the variants are strip thumbs, never
        # sliders of their own.
        "extra_sliders": list(USER_PAINT_EXTRA_SLIDERS),
        # Result pill (target screenshot): "AI-Generated Result" above
        # the preview slider. Gold, as in the screenshot — the one
        # accent the target keeps; the Generate button stays green.
        "result_pill": "AI-Generated Result",
        "media": None,
        "capabilities": {
            "title": "What the paint color visualizer does",
            "eyebrow": "PAINT COLOR VISUALIZER",
            "headline": "Preview <span class=\"cap-red\">paint</span> on your own walls",
            "items": [
                ("Preview paint on your own walls",
                 "Upload a photo and see the colour on your walls, not on a swatch card — the room, the light and the furniture stay as they are."),
                ("Compare colours on the same room",
                 "Try sage, blue, beige or a bold red on the same photo and compare them side by side before buying a tin."),
                ("Pick the surface, not just the colour",
                 "Paint all walls, one wall, the ceiling or the floor — the tool only changes the surfaces you name."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real paint photo per row (Dec 2026, alternating
            # image+text rows): row 1 the terracotta bedroom — the colour
            # on the walls, furniture and light unchanged; row 2 the
            # vaulted room in warm beige — one of the named colours on the
            # same room; row 3 the sage living room — pale sage walls with
            # a dark green sofa, the painted surface. NO row image is the
            # page hero or a main-slider image: the white / sage pair is
            # the main slider, and the vaulted-blue after is the second
            # slider. Row 1 also appears in the colour gallery below the
            # workbench, row 2 in the colour-style tiles and the variants
            # strip — flagged in the batch report. Full image, natural
            # aspect.
            "images": [
                (USER_PAINT_BEDROOM_TERRACOTTA,
                 "Bedroom with terracotta walls, a white bed and white wardrobes",
                 ""),
                (USER_PAINT_VAULTED_BEIGE,
                 "Vaulted living room with warm beige walls and a tan sofa",
                 ""),
                (USER_PAINT_LIVING_SAGE_GREEN,
                 "Living room with pale sage walls and a dark green sofa",
                 ""),
            ],
            "bullets": [
                ["Upload a photo and see the colour on your walls",
                 "not on a swatch card",
                 "the room, the light and the furniture stay as they are"],
                ["Try sage, blue, beige or a bold red on the same photo",
                 "and compare them side by side",
                 "before buying a tin"],
                ["Paint all walls",
                 "one wall, the ceiling or the floor",
                 "the tool only changes the surfaces you name"],
            ],
            "icons": ["palette", "scan", "sparkle"],
        },
        "why": {
            "title": "Why preview paint here",
            "items": [
                ("Free, no account",
                 "Try a colour without signing up or paying. The panel above works on the example photos right now."),
                ("Your light, not a showroom",
                 "A colour looks different in your room's light than on a swatch. Preview it where it will actually live."),
                ("One room, five colours",
                 "The vaulted room below shows five colour directions on the same walls — pick a thumbnail to compare them."),
                ("Keep the furniture",
                 "The sofa, the floor and the windows stay. Only the wall colour changes, so the result is still recognisably your room."),
                ("Check before you buy",
                 "A tin of paint is a commitment. Seeing the colour on your own wall first beats repainting it later."),
                ("Part of the whole house",
                 "When the colour works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the wall you want to paint fully in frame. Or choose an example image to try the panel."),
                ("Pick a colour style and a finish",
                 "Choose a colour story, the surfaces to paint and the finish — the panel keeps the furniture, windows and doors as they are."),
                ("Generate and compare",
                 "Press Generate to see the concept for your photo, then compare it with the white walls before you buy the paint."),
            ],
        },
        # Colour-example gallery — a plain data list
        # (USER_PAINT_EXAMPLES), so later owner images slot in by
        # appending a tuple. No count is promised in the copy: the
        # gallery grows as the owner sends more images.
        "styles": {
            "title": "More colour ideas to try",
            "tiles": list(USER_PAINT_EXAMPLES),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Restyle the whole room, not just the walls.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/interior-design"),
                ("AI Furniture Visualizer",
                 "See new furniture in your freshly painted room.",
                 "img/tools/interior-kitchen-contemporary.jpg", "/features/tools/furniture-visualizer"),
                ("Wall Design",
                 "Try panelling, wallpaper and feature walls.",
                 "img/tools/interior-bedroom-grey-walls.jpg", "/features/tools/wall-design"),
                ("AI Exterior Renovator",
                 "Take the colour outside — repaint the house exterior too.",
                 "img/tools/exterior-modern-house-facade.jpg", "/features/tools/exterior-renovator"),
            ],
        },
        "faq": [
            ("Is the paint color visualizer free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Which rooms can I repaint?",
             "Living rooms, bedrooms, kitchens, bathrooms and dining rooms — pick the room type in the panel, or upload any room photo."),
            ("Does it change my furniture too?",
             "No. Only the surfaces you select change colour. The furniture, floor and windows stay as they are — except the Bold Contrast variant, which also restyles the room."),
            ("How accurate is the colour?",
             "It is a preview, not a paint match. The concept shows the direction of the colour in your light, but always check a real paint sample against the wall before buying."),
            ("Can I paint just one wall?",
             "Yes. Choose Wall in Select Area, or Custom to describe exactly which wall to paint."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
        ],
        "cta": {
            "title": "Ready to see your room in a new colour?",
            "body": "Upload a photo, pick a colour story and a finish, and preview the new walls — free, no login.",
            "button": "Try Paint Color Visualizer now",
        },
        # No studio flagship for this tool (no /ai-paint-color-visualizer
        # page exists), so no studio_link — unlike the generator page.
        # The /features/paint-color-visualizer alias 301s here already.
    },
})


WORKBENCH.update({
    "/features/tools/living-room-design": {
        # Owner-supplied photos (24 Dec 2026), 15 images, one true
        # pair. Target: the competitor's Living Room Design workbench
        # screenshot (ba0c05a8...): left panel with tool dropdown,
        # upload box, floor-plan link and a 3x3 Living Room Style tile
        # grid; right Preview/History tabs, gold result pill, big
        # before/after slider. Matched in green/white/black — the
        # competitor's red Generate stays green here.
        # Own headline (not the competitor's): same promise, our own words.
        "hero_title": "See your living room restyled before you change a thing",
        "hero_lead": (
            "Upload a photo of your living room, pick a style, and preview "
            "the new layout with furniture and colours to match — free, "
            "no login."
        ),
        "hero_image": USER_LIVING_RENOVATED,
        "hero_alt": "The same living room renovated — white walls, wood floor, beige sofa and a gallery wall",
        "badges": ["Your photo is only used for your design"],
        "panel_title": "Design your living room",
        "tabs": None,
        # Tool switcher (target screenshot): a dropdown at the top of the
        # panel listing the site's living-room/interior tools; picking one
        # navigates to that tool's page (tools-v1.js [data-tool-switcher]).
        "tool_switcher": TOOL_SWITCHER_ALL,
        "upload": {
            "label": "Upload your room image",
            # The screenshot promises "Images and PDF • Max 50MB", but
            # the form only accepts JPG/PNG/WebP images, so the hint
            # keeps the honest wording used on the other owner pages.
            "hint": "Click to upload or drag and drop. JPG, PNG or WebP.",
        },
        # Floor-plan link (target screenshot): "Have a floor plan? Try
        # Floor Plan Rendering" under the upload box. It points at the
        # site's real floor plan generator — the template renders it
        # only when a page sets workbench.floor_plan_link.
        "floor_plan_link": {"href": "/floor-plan-generator", "label": "Try Floor Plan Rendering"},
        "groups": [
            # Living Room Style (target screenshot): the 3x3 grid of
            # nine style tiles, each an owner image. The options carry
            # an "image" so the template renders tiles instead of text
            # pills (see wb_group in site_section.html). Default Modern
            # matches the main slider's renovated result, so the panel,
            # the prompt and the slider agree on first render.
            {"id": "living-room-style", "label": "Living Room Style",
             "options": list(USER_LIVING_STYLE_TILES), "default": "Modern", "tiles": True},
        ],
        "selects": [
            # Model sits at the panel bottom, above Generate — the tool has
            # one model only, Basic, free. No higher tier exists on this site.
            # The screenshot's "Fast & efficient" model note has no slot in
            # the shared select markup, so it is not rendered.
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            # The one true pair on this page: the SAME living room
            # photographed twice — empty old room, then renovated. The
            # modal offers the pair first.
            (USER_LIVING_EMPTY_OLD, "Empty old living room with striped wallpaper, brown carpet and a bare bulb", "Empty old living room"),
            (USER_LIVING_RENOVATED, "The same living room renovated — white walls, wood floor, beige sofa and a gallery wall", "Renovated living room"),
        ],
        "prompt_template": (
            "Design this living room in {living-room-style} style. Keep "
            "the existing windows, doors, floor and room dimensions — "
            "restyle the furniture, colours and lighting to match the style."
        ),
        "photo_preset": ("interiors", "Living room design"),
        "slider": {
            # Owner-supplied true pair (24 Dec 2026), the MAIN slider:
            # the SAME living room photographed twice — empty old room
            # (striped wallpaper, brown carpet), then renovated
            # (white walls, wood floor, beige sofa, gallery wall).
            # Direction is empty -> renovated: this tool restyles a
            # living room. This is the centrepiece in the preview box,
            # and it is the exact pair in the target screenshot's main
            # before/after.
            "before": USER_LIVING_EMPTY_OLD,
            "after": USER_LIVING_RENOVATED,
            "before_alt": "Empty old living room with striped wallpaper, brown carpet and a bare bulb",
            "after_alt": "The same living room renovated — white walls, wood floor, beige sofa and a gallery wall",
            "wood_tint": False,
        },
        # Result pill (target screenshot): "AI-Generated Result" above
        # the preview slider. Gold, as in the screenshot — the one
        # accent the target keeps; the Generate button stays green.
        "result_pill": "AI-Generated Result",
        "media": None,
        "capabilities": {
            "title": "What the living room designer does",
            "eyebrow": "LIVING ROOM DESIGN",
            "headline": "Restyle the whole <span class=\"cap-red\">room</span> at once",
            "items": [
                ("Restyle the whole room at once",
                 "Pick a style and see the furniture, colours and lighting change together — not one swatch at a time, but the room as it would actually look."),
                ("Compare empty and renovated on the same photo",
                 "The same viewpoint shows the difference honestly, before and after, so you can judge the style against your own room."),
                ("Nine styles on the same room",
                 "Modern, Scandinavian, Minimalist, Industrial, Bohemian, Luxury, New Chinese, European or Mediterranean — try each on your photo and compare."),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real living-room photo per row (Dec 2026, alternating
            # image+text rows): row 1 the elegant cream room — furniture,
            # colours and lighting all changed together; row 2 the
            # wood-panelled fireplace room — a finished living room to
            # judge the style against. NO row image is the page hero or a
            # main-slider image: the renovated room was both, so row 2 was
            # swapped (26 Dec 2026). Row 3 has NO image: the Luxury style
            # tile is square (1.00) and would dominate the section, the
            # other style tiles are square too, and the Modern White and
            # Grey Sofa examples still carry the sparkle watermark
            # bottom-right — no distinct fitting wide image exists in this
            # section's own set, so the row uses the shared placeholder
            # (below). Row 2 also appears as a small explore
            # card below the workbench — flagged in the batch report. Full
            # image, natural aspect.
            "images": [
                (USER_LIVING_ELEGANT_CREAM,
                 "Elegant living room with a cream sofa, dark wood, chandelier and heavy curtains",
                 ""),
                ("img/tools/interior-living-room-fireplace.jpg",
                 "Wood-panelled living room with a stone fireplace, dark sofas and sunlight",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["Furniture, colours and lighting change together",
                 "Not one swatch at a time",
                 "The room as it would actually look"],
                ["The same viewpoint",
                 "Shows the difference honestly, before and after",
                 "Judge the style against your own room"],
                ["Modern, Scandinavian, Minimalist, Industrial, Bohemian",
                 "Luxury, New Chinese, European or Mediterranean",
                 "Try each on your photo and compare"],
            ],
            "icons": ["sparkle", "scan", "palette"],
        },
        "why": {
            "title": "Why restyle your living room here",
            "items": [
                ("Free, no account",
                 "Try a style without signing up or paying. The panel above works on the example photos right now."),
                ("Your room, not a showroom",
                 "A style looks different in your room's light and proportions than in a catalogue. Preview it where it will actually live."),
                ("Keep the room shell",
                 "The windows, doors and floor stay. Only the furniture, colours and lighting change, so the result is still recognisably your room."),
                ("Compare styles honestly",
                 "The same photo in nine styles — the layout and light stay put, so the style is the only thing that changes."),
                ("Check before you buy",
                 "A sofa is a commitment. Seeing the style on your own room first beats ordering furniture that does not fit the space."),
                ("Part of the whole house",
                 "When a style works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your living room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Pick a living room style",
                 "Choose one of the nine styles in the panel — Modern, Scandinavian, Minimalist, Industrial, Bohemian, Luxury, New Chinese, European or Mediterranean."),
                ("Generate and compare",
                 "Press Generate to see the concept for your photo, then drag the slider to compare it with the room as it is now."),
            ],
        },
        # Example living rooms — a plain data list
        # (USER_LIVING_EXAMPLES), so later owner images slot in by
        # appending a tuple. No count is promised in the copy: the
        # gallery grows as the owner sends more images. The blue-sofa
        # luxury room is NOT in this gallery: it is already the Luxury
        # style tile in the panel, and no room appears twice on the page.
        "styles": {
            "title": "More living rooms to try",
            "tiles": list(USER_LIVING_EXAMPLES),
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Restyle any room, not just the living room.",
                 "img/tools/interior-living-room-fireplace.jpg", "/features/interior-design"),
                ("AI Furniture Visualizer",
                 "See new furniture in your freshly styled living room.",
                 "img/tools/interior-kitchen-contemporary.jpg", "/features/tools/furniture-visualizer"),
                ("Paint Color Visualizer",
                 "Try a new wall colour in the same room.",
                 "img/tools/interior-bedroom-grey-walls.jpg", "/features/material-color-swap"),
                ("AI Room Cleaner",
                 "Start from an empty room before you restyle it.",
                 "img/tools/interior-empty-living-room.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the living room designer free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Which styles can I try?",
             "Nine: Modern, Scandinavian, Minimalist, Industrial, Bohemian, Luxury, New Chinese, European and Mediterranean — pick one in the panel."),
            ("Does it change my windows and doors?",
             "No. The room shell stays — windows, doors and floor are kept, and only the furniture, colours and lighting are restyled."),
            ("Can I use my own photo?",
             "Yes. Upload a photo of your living room, or pick one of the example photos on the page to try the panel first."),
            ("Do I need a floor plan?",
             "No. A photo is enough. If you have a floor plan, the link under the upload box opens the floor plan generator."),
            ("What happens if image generation is unavailable?",
             "The panel shows a short message and stays usable. Wait a moment and press Generate again, or try one of the example photos on the page first."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is only used to make your design."),
        ],
        "cta": {
            "title": "Ready to restyle your living room?",
            "body": "Upload a photo, pick a style, and preview the new room — free, no login.",
            "button": "Try Living Room Design now",
        },
        # No studio flagship for this tool (no /ai-living-room-design
        # page exists), so no studio_link. The /use/ai-living-room-design
        # thin preset 301s here via ALIASES_ADD below.
    },
})


# ---------------------------------------------------------------------------
# Page additions (parent merges into PAGES in core/site_sections.py).
# Only two pages need additions:
# - /features/interior-design: the existing PAGES entry already has the
#   right title/summary, but its long guide sections are replaced by the
#   workbench at render time, so a concise replacement is kept here for
#   any non-workbench rendering. Title/summary/action/image/alt/related
#   are deliberately omitted so the existing values are kept.
# - /features/tools/cabinet-design: a NEW page (currently a 404), so the
#   full Page fields are given.
# - /features/tools/furniture-replacement: an EXISTING thin preset page
#   (generated from the design-directory "Furniture replacement" label),
#   so the full Page fields are given to replace the preset copy — the
#   workbench entry above renders the tool panel and sliders at render
#   time. Adding it here also puts it on /ai-studio and the sitemap.
# - /features/tools/furniture-generator: the same again — an EXISTING
#   thin preset page (generated from the design-directory "Furniture
#   generator" label). Full Page fields replace the preset copy; the
#   workbench entry above renders the tool panel, the empty->furnished
#   slider and the concepts gallery at render time.
# - /features/tools/furniture-visualizer: the same again — an EXISTING
#   thin preset page (generated from the design-directory "Furniture
#   visualizer" label). Full Page fields replace the preset copy; the
#   workbench entry above renders the tool panel, the empty->furnished
#   slider and the looks gallery at render time.
# - /features/material-color-swap: the same again — an EXISTING thin
#   preset page (generated from the design-directory "Interior paint"
#   task). Full Page fields replace the preset copy; the workbench
#   entry above renders the tool panel, the white->sage slider, the
#   vaulted-room slider and the colour gallery at render time.
# Every other workbench page keeps its existing PAGES entry as-is.
# ---------------------------------------------------------------------------
PAGE_ADDITIONS = {
    "/features/interior-design": {
        "sections": (
            ("Measure before you redesign",
             "Write down the usable width and depth, ceiling height, each door opening, and the locations of radiators, outlets and fixed joinery. Measure to the inside faces of the walls and check for projecting trim. Record the position of a window from the nearest corner so the same measurements can be used to place furniture in Plan Studio."),
            ("A worked living room brief",
             "Consider a 4.2 m by 3.4 m living room. Compare a 2.1 m sofa and a 1.8 m sofa against the same wall: the shorter sofa leaves 30 cm more wall length for a side table or circulation. Make a second plan with the chair pulled out and the entry door open — if people cannot get from the door to the adjoining space easily, move the table or choose shallower furniture before changing the room's palette."),
            ("Copy-ready prompts",
             "For a living room, try: Keep the existing window and doorway. Add a low oak coffee table, sage sofa and linen curtain. For a bedroom, try: Keep the wardrobe and bed position. Compare a warm wall finish and lamps with enough clearance beside the bed. If the result changes the room shell, re-state the fixed features and compare the result against the original viewpoint."),
        ),
    },
    "/features/tools/cabinet-design": {
        "title": "AI Cabinet Design",
        "summary": (
            "See new cabinets in your own room before you buy. Try kitchen "
            "cabinets, bathroom vanities, wardrobes and walk-in closets — "
            "free, no login."
        ),
        "sections": (
            ("Measure the wall first",
             "Record the wall length and height, door swings, and the positions of sinks, hobs and sockets before choosing a cabinet type. A concept cannot measure your wall — check every idea against those numbers before ordering."),
            ("Choose the storage, not just the fronts",
             "Decide what goes inside before the door style: drawers for pots, hanging rails for clothes, shelves for display. The fronts are the last choice, not the first."),
            ("Compare finishes on the same photo",
             "White, wood, grey and gloss look different in your light than in a showroom. Compare them on the same photo of your room, then check a real sample against the wall."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Furniture+generator#photo-studio",
        ),
        "image": "tools/interior-modern-kitchen.jpg",
        "alt": "Modern kitchen with beige gloss cabinets and a white worktop",
        "related": ("/features/interior-design", "/features/declutter-empty-room", "/use/ai-kitchen-design"),
        "kind": "feature",
    },
    "/features/tools/furniture-replacement": {
        "title": "AI Furniture Replacement",
        "summary": (
            "Swap the furniture, keep the room. Replace a sofa, bed, dining "
            "table or kitchen cabinets in your own photo and compare old "
            "and new side by side — free, no login."
        ),
        "sections": (
            ("Measure the furniture first",
             "Record the width and depth of the piece you want to replace, plus the doorways it must come through. A concept cannot measure your room — check every idea against those numbers before ordering."),
            ("Replace the piece, not the room",
             "Decide which furniture changes before the style: the sofa, the bed, the cabinets. The walls, windows and doors stay — only the named pieces change."),
            ("Compare old and new on the same photo",
             "The same viewpoint shows the difference honestly. Check the scale against the real room before buying — a concept can make furniture look bigger or smaller than it is."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Furniture+replacement#photo-studio",
        ),
        "image": "tools/interior-living-room-grey-sofa.jpg",
        "alt": "Furnished living room with a grey sofa and a coffee table",
        "related": ("/features/interior-design", "/features/tools/cabinet-design", "/features/declutter-empty-room"),
        "kind": "feature",
    },
    "/features/tools/furniture-generator": {
        # An EXISTING thin preset page (generated from the
        # design-directory "Furniture generator" label), so the full
        # Page fields are given to replace the preset copy — the
        # workbench entry above renders the tool panel and sliders at
        # render time. Adding it here also keeps it on /ai-studio and
        # the sitemap with the new title and summary. The listing
        # image stays a stock photo on purpose (same reason as the
        # cabinet and furniture pages): pointing it at an owner file
        # would put that file on listing pages too.
        "title": "AI Furniture Generator",
        "summary": (
            "Generate furniture made for your room. Furnish an empty "
            "room with a new sofa, bed or dining set and compare empty "
            "and furnished side by side — free, no login."
        ),
        "sections": (
            ("Measure the room first",
             "Record the width and depth of the empty room, plus the doorways furniture must come through. A concept cannot measure your room — check every idea against those numbers before ordering."),
            ("Generate the piece, not the room",
             "Decide which furniture to generate before the style: the sofa, the bed, the dining set. The walls, windows and doors stay — only new furniture is added."),
            ("Compare empty and furnished on the same photo",
             "The same viewpoint shows the difference honestly. Check the scale against the real room before buying — a concept can make furniture look bigger or smaller than it is."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Furniture+generator#photo-studio",
        ),
        "image": "real-photos/isometric-3d-interior-kitchen-living-room.jpg",
        "alt": "Kitchen and living-room furniture arranged in an isometric concept",
        "related": ("/features/interior-design", "/features/tools/furniture-replacement", "/features/declutter-empty-room"),
        "kind": "feature",
    },
    "/features/tools/furniture-visualizer": {
        # An EXISTING thin preset page (generated from the
        # design-directory "Furniture visualizer" label), so the full
        # Page fields are given to replace the preset copy — the
        # workbench entry above renders the tool panel and sliders at
        # render time. Adding it here also keeps it on /ai-studio and
        # the sitemap with the new title and summary. The listing
        # image stays a stock photo on purpose (same reason as the
        # cabinet, furniture and generator pages): pointing it at an
        # owner file would put that file on listing pages too.
        "title": "AI Furniture Visualizer",
        "summary": (
            "See furniture in your room before you buy it. Stage a sofa, "
            "chair or dining set in your own photo and compare empty and "
            "staged side by side — free, no login."
        ),
        "sections": (
            ("Measure the room first",
             "Record the width and depth of the empty room, plus the doorways furniture must come through. A concept cannot measure your room — check every idea against those numbers before ordering."),
            ("Stage the piece, not the room",
             "Decide which furniture to stage before the style: the sofa, the chair, the coffee table. The walls, windows and doors stay — only new furniture is placed."),
            ("Compare empty and staged on the same photo",
             "The same viewpoint shows the difference honestly. Check the scale against the real room before buying — a concept can make furniture look bigger or smaller than it is."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Furniture+visualizer#photo-studio",
        ),
        "image": "tools/interior-living-room-fireplace.jpg",
        "alt": "Furnished living room with a sofa and a fireplace",
        "related": ("/features/interior-design", "/features/tools/furniture-generator", "/features/tools/furniture-replacement"),
        "kind": "feature",
    },
    "/features/material-color-swap": {
        # An EXISTING thin preset page (generated from the
        # design-directory "Interior paint" task), so the full Page
        # fields are given to replace the preset copy — the workbench
        # entry above renders the tool panel and sliders at render
        # time. Adding it here also keeps it on /ai-studio and the
        # sitemap with the new title and summary. The listing image
        # stays a stock photo on purpose (same reason as the cabinet,
        # furniture, generator and visualizer pages): pointing it at
        # an owner file would put that file on listing pages too.
        "title": "Paint Color Visualizer",
        "summary": (
            "Preview wall paint colours on your own room photo. Try sage, "
            "blue, terracotta and more on the same walls and compare before "
            "and after — free, no login."
        ),
        "sections": (
            ("Test the colour in your light first",
             "Record the room's daylight direction and the lamps you use at night before choosing a colour. A concept cannot measure your light — check every idea on the same photo, then check a real paint sample against the wall."),
            ("Paint the walls, not the room",
             "Decide which surfaces change before the colour: all walls, one wall, the ceiling or the floor. The furniture, windows and doors stay — only the named surfaces change."),
            ("Compare white and coloured on the same photo",
             "The same viewpoint shows the difference honestly. A colour looks different in your light than in a swatch book — compare it on your own photo, then check a real sample."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Interior+paint#photo-studio",
        ),
        "image": "tools/interior-living-room-neutral.jpg",
        "alt": "Living room with neutral walls and a sofa",
        "related": ("/features/interior-design", "/features/tools/furniture-visualizer", "/features/tools/wall-design"),
        "kind": "feature",
    },
    "/features/tools/living-room-design": {
        # An EXISTING thin preset page (generated from the
        # design-directory "Living room design" label), so the full Page
        # fields are given to replace the preset copy — the workbench
        # entry above renders the tool panel and sliders at render
        # time. Adding it here also puts it on /ai-studio and the
        # sitemap with the new title and summary. The listing image
        # stays a stock photo on purpose (same reason as the cabinet,
        # furniture, generator, visualizer and paint pages): pointing
        # it at an owner file would put that file on listing pages too.
        "title": "Living Room Design",
        "summary": (
            "Restyle your living room in nine styles — Modern, "
            "Scandinavian, Minimalist, Industrial, Bohemian, Luxury, New "
            "Chinese, European or Mediterranean — and compare empty and "
            "renovated on the same photo, free, no login."
        ),
        "sections": (
            ("Measure the room first",
             "Record the width and depth of the living room, plus the doorways furniture must come through and the window positions. A concept cannot measure your room — check every idea against those numbers before ordering."),
            ("Pick the style, then the furniture",
             "Decide the style before the sofa: the style sets the colours, materials and lighting, and the furniture follows it. Comparing nine styles on the same photo shows which one actually fits your room."),
            ("Compare empty and renovated on the same photo",
             "The same viewpoint shows the difference honestly. Check the scale against the real room before buying — a concept can make furniture look bigger or smaller than it is."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Living+room+design#photo-studio",
        ),
        "image": "tools/interior-living-room-fireplace.jpg",
        "alt": "Warm wood-panelled living room with a white fireplace, sofas and a coffee table",
        "related": ("/features/interior-design", "/features/tools/furniture-visualizer", "/features/declutter-empty-room"),
        "kind": "feature",
    },
}


# /features/tools/furniture-removal is a pure duplicate of the Declutter &
# Empty Room page (same PHOTO_TASKS preset, "Furniture removal"): 301 it to
# the canonical page rather than building a second page.
# /features/tools/kitchen-design is the same kind of duplicate of the
# Kitchen Design workbench at /use/ai-kitchen-design (same PHOTO_TASKS
# preset, "Kitchen design", owner photos, 24 Dec 2026): 301 it there.
# /use/ai-living-room-design is the same again: a thin preset page for
# the same "Living room design" preset as the workbench at
# /features/tools/living-room-design (owner photos, 24 Dec 2026).
# 301 it to the workbench rather than keeping two different thin pages.
# /features/tools/bedroom-design is the same kind of duplicate of the
# Bedroom Design workbench at /use/ai-bedroom-design (same PHOTO_TASKS
# preset, "Bedroom design", owner photos, 24 Dec 2026): 301 it there.
# /features/tools/bathroom-design is the same kind of duplicate of the
# Bathroom Design workbench at /use/ai-bathroom-design (same PHOTO_TASKS
# preset, "Bathroom design", owner photos, 24 Dec 2026): 301 it there.
ALIASES_ADD = {
    "/features/tools/furniture-removal": "/features/declutter-empty-room",
    "/features/tools/kitchen-design": "/use/ai-kitchen-design",
    "/use/ai-living-room-design": "/features/tools/living-room-design",
    "/features/tools/bedroom-design": "/use/ai-bedroom-design",
    "/features/tools/bathroom-design": "/use/ai-bathroom-design",
}


# No new before/after pairs: the only true pair in this section is the
# interior-design pair, which is already in COMPARISON_IMAGES in
# site_sections.py. Nothing else in this section has a true pair.
COMPARISON_ADD = {}


# No LEGACY_FEATURE_LABELS corrections needed: "Furniture removal" already
# maps to /features/declutter-empty-room and "AI room design" already maps
# to /features/tools/room-design-concept.
MENU_FIXES = []


# No new images needed: every image referenced above already exists on disk
# (static/img/features/interior-design-before/after-1200.webp and the ten
# Pexels files under static/img/tools/, sources in the demo-repo README.md).
IMAGES_NEEDED = []
