"""Workbench data — Section 2: Exterior & Landscape.

Pure data only: dicts, tuples and strings. No imports of site modules,
no side effects. Parent merges this into core/site_sections.py.

Image honesty notes (verified 2026-12-24, updated 2026-12-25):
- exterior-design before/after webps are the site's own TRUE same-house
  pair (cracked beige stucco house -> same house renovated with stone
  veneer and taupe stucco).
- static/img/features/preview-garden.jpg and static/img/house-dusk.webp
  show the SAME house at dusk (preview-garden.jpg is a crop of the same
  render), so they must never be paired as a before/after.
- Two new free-licence Pexels photos were downloaded into
  static/img/tools/ (see IMAGES_NEEDED): a real backyard and a real
  planted garden patio. Both were viewed to confirm what they show.
  The 2026-12-25 exterior build replaces both with owner-supplied
  images (user-backyard-firepit-patio.webp, user-garden-cottage-bloom.webp).
- 2026-12-25 exterior build (217 owner images, all viewed): TRUE
  same-place pairs verified by direct viewing — Landscaping main
  (unlandscaped boxy house -> same house landscaped) and second
  (plain lawn -> formal rose garden, same house rear); Exterior Paint
  main (green Craftsman -> same house blue-grey) and second
  (terracotta Craftsman -> same house beige). The two Craftsman paint
  pairs are four colourways of ONE house. The six roof before/after
  images are labelled composites in single files (grey shingle ->
  black metal, one Mediterranean shingle -> terracotta) — shown whole,
  never split. Deck: the verified 3-member same-deck style set (white /
  warm wood / dark grey, metal / none / glass railing) is the style
  picker. Material (7) and Railing (5) are ALSO verified same-deck
  image-tile modals now, from the 12 new images the owner sent 26 Dec
  2026 — the same modern two-storey house and the same wooden deck from
  the same viewpoint, 7 finishes and 5 railings, defaults Cedar and No
  Railing. Patio: the 4-member same-patio
  style set (Modern /
  Mediterranean / Rustic / Classic) is the style picker. No badges
  ("Free to try" / "No signup") on any exterior page in this build.
- The two Pexels photos above are no longer used by any exterior page
  after this build; they stay on disk (other pages may reference them).
"""

WORKBENCH = {
    "/features/tools/exterior-renovator": {
        "hero_title": "Renovate your house exterior from one photo",
        "hero_lead": (
            "Upload a photo of your house and try a new facade before anyone "
            "picks up a brush: change the style, the colours and the exterior "
            "details, then compare the concept with the original photo."
        ),
        "hero_image": "img/features/exterior-design-after-1200.webp",
        "hero_alt": "Renovated two-storey house exterior with stone veneer and taupe stucco",
        "panel_title": "Redesign your exterior",
        "tabs": [("design", "Design"), ("edit", "Edit")],
        "upload": {
            "label": "Upload a photo of your house",
            "hint": "JPG, PNG or WebP. A straight-on daytime photo works best.",
        },
        "groups": [
            {
                "id": "style",
                "tab": "design",
                "label": "Preset style",
                "options": [
                    "Modern", "Contemporary", "Traditional", "Mediterranean",
                    "Rustic", "Scandinavian", "Craftsman", "Cottage", "Tudor",
                    "Colonial", "Spanish", "Victorian", "Coastal", "Japanese",
                    "Zen", "Classic", "Ranch", "Bungalow", "Farmhouse",
                    "Mid-Century Modern", "Art Deco", "Georgian",
                    "French Provincial", "Industrial", "Minimalist", "Prairie",
                    "Cape Cod", "Chalet", "Greek Revival", "Dutch Colonial",
                    "Split-Level",
                ],
                "default": "Modern",
            },
            {
                "id": "colour",
                "tab": "design",
                "label": "Colour palette",
                "options": [
                    "Warm White", "Taupe", "Sage Green", "Terracotta",
                    "Charcoal", "Timber Brown", "Stone Grey", "Cream",
                ],
                "default": "Warm White",
            },
            {
                "id": "elements",
                "tab": "design",
                "label": "Exterior elements",
                "options": [
                    "Shutters", "Canopy", "Greenery", "Wood Slats",
                    "Decorative Trim",
                ],
                "default": "Greenery",
            },
            {
                "id": "edit-action",
                "tab": "edit",
                "label": "Custom edit",
                "options": [
                    "Remove Objects", "Change Materials", "Add Elements",
                ],
                "default": "Change Materials",
            },
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": {
            "id": "example-images",
            "title": "Choose an example photo",
            "button_label": "Use an example photo",
            "output_label": "Example photo",
            "options": [
                "Street view before renovation",
                "Renovated facade example",
            ],
        },
        "example_images": [
            (
                "img/features/exterior-design-before-1200.webp",
                "Two-storey house with cracked beige stucco before renovation",
                "Before — cracked stucco",
            ),
            (
                "img/features/exterior-design-after-1200.webp",
                "The same house renovated with stone veneer and taupe stucco",
                "After — stone and taupe stucco",
            ),
        ],
        "prompt_template": (
            "Redesign this house exterior in {style} style with a {colour} "
            "palette, keeping the window and door openings."
        ),
        "photo_preset": ("outdoor-design", "House exterior"),
        "slider": {
            "before": "img/features/exterior-design-before-1200.webp",
            "after": "img/features/exterior-design-after-1200.webp",
            "before_alt": "Two-storey house with cracked beige stucco before renovation",
            "after_alt": "The same house renovated with stone veneer and taupe stucco",
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the exterior renovator does",
            "eyebrow": "EXTERIOR RENOVATOR",
            "headline": "Renovate your house <span class=\"cap-red\">exterior</span> from one photo",
            "items": [
                (
                    "Try a preset style",
                    "Pick from 31 facade styles, from Modern and Scandinavian "
                    "to Tudor and Mediterranean, and see the whole front of "
                    "the house change at once.",
                ),
                (
                    "Edit one thing at a time",
                    "Use Custom Edit to remove an object, change a material "
                    "or add an element, and describe the change in your own "
                    "words.",
                ),
                (
                    "Compare from the same viewpoint",
                    "Every concept is compared against your original photo, "
                    "so windows, doors and the roofline stay where they are.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real renovator photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the white Cape Cod cottage — one
            # of the 31 preset styles, the whole front changed at once.
            # Row 2 is imageless: the only image that shows the edit
            # itself is the dilapidated house (user-renovator-
            # dilapidated.webp), and it is 1.778 wide against the
            # section's 1.333 pair, so it would dominate the section;
            # no distinct fitting 1.333 image exists for this row.
            # Row 3 the red-brick Dutch Colonial with gambrel roof —
            # a straight-on front, windows, doors and roofline all
            # visible, the original photo to compare against.
            # NOTE: the template pairs images to rows in order
            # (images[i] sits next to row i+1) and cannot skip a
            # middle row, so the Colonial sits next to row 2 and row 3
            # renders imageless (cap-row-single) — see report.
            # Both row images also appear as explore cards on this
            # page (Cape Cod -> Garden Design, Colonial Gambrel ->
            # Landscaping). Aspects measured with PIL: both 1.333,
            # spread 1.000. Full image, natural aspect. Bullets drawn
            # only from each row's own copy; no new words. No captions
            # (no figcaption in the competitor rows).
            "images": [
                ("img/tools/user-renovator-cape-cod.webp",
                 "White Cape Cod cottage with a shingle roof, dormer windows and a wood front door",
                 ""),
                ("img/tools/user-renovator-colonial-gambrel.webp",
                 "Red-brick Dutch Colonial house with a gambrel roof, white portico and black shutters",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["Pick from 31 facade styles",
                 "From Modern and Scandinavian to Tudor and Mediterranean",
                 "See the whole front of the house change at once"],
                ["Use Custom Edit",
                 "Remove an object, change a material or add an element",
                 "Describe the change in your own words"],
                ["Every concept is compared against your original photo",
                 "Windows, doors and the roofline",
                 "Stay where they are"],
            ],
            "icons": ["palette", "sparkle", "scan"],
        },
        "why": {
            "title": "Why renovate the facade on screen first",
            "items": [
                (
                    "See the style before you commit",
                    "A style name means little until you see it on your own "
                    "house. Try several and keep the one that fits.",
                ),
                (
                    "Keep what must stay",
                    "Openings, rooflines and the neighbours stay in the "
                    "photo, so the concept stays honest about the house.",
                ),
                (
                    "Test colours in daylight",
                    "A colour that looks good on a swatch can look different "
                    "on a whole wall. Check it on the full facade first.",
                ),
                (
                    "Small changes, clearly shown",
                    "Shutters, a canopy or wood slats can be tried one at a "
                    "time instead of all at once.",
                ),
                (
                    "Free, no login",
                    "Upload a photo and try a concept without an account.",
                ),
                (
                    "A clear brief for the builder",
                    "Take the original photo and the concept you liked to "
                    "your contractor, so the conversation starts from a "
                    "picture, not a guess.",
                ),
            ],
        },
        "steps": {
            "title": "How to renovate your exterior online",
            "items": [
                (
                    "Upload your house photo",
                    "Take a straight-on daytime photo. Note the windows, "
                    "doors and rooflines that must stay.",
                ),
                (
                    "Pick a style, colours and details",
                    "Choose a preset style or describe a custom edit, then "
                    "set the palette and the exterior elements to keep.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and drag the slider against the "
                    "original before deciding anything.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscaping",
                    "Plan paths and planting for the front or back yard.",
                    "img/tools/user-renovator-colonial-gambrel.webp",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-renovator-cape-cod.webp",
                    "/features/tools/garden-design",
                ),
                (
                    "AI Exterior Design",
                    "Compare facade finishes and porch details on a photo.",
                    "img/tools/user-renovator-dilapidated.webp",
                    "/features/exterior-design",
                ),
            ],
        },
        "faq": [
            (
                "Is the exterior renovator free?",
                "Yes. Upload a photo, pick a style and generate a concept "
                "without an account or a payment.",
            ),
            (
                "What photo works best?",
                "A straight-on daytime photo of the whole front, with the "
                "windows, doors and roofline visible.",
            ),
            (
                "Will it keep my windows and doors where they are?",
                "The prompt asks for the openings to be kept. Always check "
                "the result against the original photo before acting on it.",
            ),
            (
                "Can I change just one thing, like the paint?",
                "Yes — use the Edit tab and describe the single change, for "
                "example a new facade colour while keeping the brick and "
                "roof finishes.",
            ),
            (
                "Does a concept replace a professional check?",
                "No. Check weather exposure, fire requirements and local "
                "planning restrictions before choosing cladding or colours.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to see your house in a new style?",
            "body": "Upload a photo of your house and try a new facade — free, no login.",
            "button": "Try Exterior Renovator now",
        },
        "studio_link": None,
    },
    "/features/landscaping": {
        "hero_title": "Design Your Perfect Landscape from a Photo",
        "hero_section_title": "Free AI Landscape Design — Front Yard Landscaping Generator from Photo",
        "hero_accent": "Front Yard Landscaping Generator",
        "hero_lead": (
            "Upload a photo of your yard and design the landscape — paths, planting, patios and seating, previewed on your own plot."
        ),
        "hero_image": "img/tools/user-landscape-boxy-after.webp",
        "hero_alt": "The same modern house landscaped — lawn, boxwood balls, round trees, stone path and water channel",
        "hero_section_image": "img/tools/user-landscape-rear-pond.webp",
        "hero_section_alt": "Modern house rear patio with a pond and ornamental grasses at dusk",
        "panel_title": "Plan your landscape",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your yard",
            "hint": "JPG, PNG or WebP. Show the boundary, the house and the area to change.",
        },
        "groups": [
            {
                "id": "style",
                "label": "Landscape style",
                "tiles": True,
                "options": [
                    {"label": "Modern", "image": "img/tools/user-landscape-modern.webp", "alt": "White and wood two-storey house with a dark metal roof, a dark garage and garden beds at the street front"},
                    {"label": "Scandinavian", "image": "img/tools/user-deck-black-timber.webp", "alt": "Dark/black timber two-storey house with a birch tree, wood deck steps, ornamental grasses and gravel"},
                    {"label": "Japanese", "image": "img/tools/user-landscape-japanese.webp", "alt": "Wood and white modern house with a Japanese garden, koi pond, raked gravel, stone lantern and red maple at dusk"},
                    {"label": "Geometric Beds", "image": "img/tools/user-landscape-fountain-parterre.webp", "alt": "Formal parterre garden with a central white fountain and white roses at dusk"},
                    {"label": "French Formal", "image": "img/tools/user-landscape-french-formal.webp", "alt": "Grand French chateau with a formal parterre garden and a central fountain in daylight"},
                    {"label": "Mediterranean", "image": "img/tools/user-paint-villa-mediterranean.webp", "alt": "Stucco villa with a bougainvillea pergola, terracotta pots, lavender and cypress"},
                    {"label": "Meadow", "image": "img/tools/user-landscape-wildflower.webp", "alt": "Modern two-storey house rear with a wildflower garden, a gravel path and a fire-pit patio at dusk"},
                    {"label": "English Cottage", "image": "img/tools/user-doorwindow-thatched.webp", "alt": "Thatched cottage with a dense cottage flower garden, purple foxgloves and a picket fence"},
                    {"label": "Australian Native", "image": "img/tools/user-landscape-australian-native.webp", "alt": "Modern timber house with a native garden path of grass trees, kangaroo paw and eucalyptus"},
                    {"label": "Cozy Space", "image": "img/tools/user-landscape-brick-courtyard.webp", "alt": "Red-brick rear courtyard at dusk with a fire-pit lounge, string lights and outdoor sofas"},
                    {"label": "Minimalist", "image": "img/tools/user-landscape-minimalist.webp", "alt": "Modern white and wood two-storey house at dusk with a clean concrete patio, minimal planting, boulders and ornamental grasses"},
                    {"label": "Classic", "image": "img/tools/user-landscape-classic.webp", "alt": "Grand white colonial house with columns, a formal symmetrical garden, a central fountain, a rose arch and boxwood parterre"},
                ],
                "default": "Modern",
                "modal": None,
            },
            {
                "id": "colour",
                "label": "Colour palette",
                "options": [
                    "Green and Stone", "Warm Terracotta", "Cool Grey",
                    "Flowering Colour", "Native Greens",
                ],
                "default": "Green and Stone",
            },
            {
                "id": "elements",
                "label": "Exterior elements",
                "options": [
                    "Plants", "Flowers", "Shrubs", "Trees", "Ground Cover",
                    "Potted Plants", "Pathway", "Garden Bed", "Rocks",
                    "Fence", "Water Feature", "Seating", "Fire Pit"
                ],
                "default": "Plants",
                "modal": {
                    "id": "landscape-elements-modal",
                    "title": "Elements",
                    "tiles": [
                        {
                            "label": "Plants",
                            "image": "img/tools/user-gardenplan-raised-beds.webp",
                            "alt": "Backyard vegetable and flower garden with raised wooden beds and gravel paths"
                        },
                        {
                            "label": "Flowers",
                            "image": "img/tools/user-garden-elements-flowers.webp",
                            "alt": "Flower-bed close-up with white hydrangeas and red azaleas"
                        },
                        {
                            "label": "Shrubs",
                            "image": "img/tools/user-garden-elements-shrubs.webp",
                            "alt": "Manicured lawn with a tall arborvitae hedge wall and a curved shrub bed"
                        },
                        {
                            "label": "Trees",
                            "image": "img/tools/user-garden-elements-trees.webp",
                            "alt": "Red Japanese maple in autumn foliage, close-up"
                        },
                        {
                            "label": "Ground Cover",
                            "image": "img/tools/user-garden-elements-groundcover.webp",
                            "alt": "Sedum succulent groundcover, close-up"
                        },
                        {
                            "label": "Potted Plants",
                            "image": "img/tools/user-gardenplan-planters-patio.webp",
                            "alt": "Terracotta and stone planters with boxwood and flowers on a stone patio"
                        },
                        {
                            "label": "Pathway",
                            "image": "img/tools/user-garden-elements-pathway.webp",
                            "alt": "Garden path at dusk to a pergola patio, curved flagstone with lit bollards and fire-pit seating"
                        },
                        {
                            "label": "Garden Bed",
                            "image": "img/tools/user-gardenland-planters.webp",
                            "alt": "Two weathered-wood raised planter boxes with flowers by a terracotta wall"
                        },
                        {
                            "label": "Rocks",
                            "image": "img/tools/user-garden-elements-rocks.webp",
                            "alt": "Large grey boulder in a garden bed, close-up"
                        },
                        {
                            "label": "Fence",
                            "image": "img/tools/user-garden-elements-fence.webp",
                            "alt": "Small walled courtyard enclosed by light wood slat fence panels with planters and daybeds"
                        },
                        {
                            "label": "Water Feature",
                            "image": "img/tools/user-garden-waterfall-pond.webp",
                            "alt": "Stone waterfall wall flowing into a pond with hostas and ferns"
                        },
                        {
                            "label": "Seating",
                            "image": "img/tools/user-garden-elements-seating.webp",
                            "alt": "Single cream cushioned outdoor lounge chair on a patio with potted plants"
                        },
                        {
                            "label": "Fire Pit",
                            "image": "img/tools/user-garden-elements-firepit.webp",
                            "alt": "Garden fire-pit nook at dusk with a round concrete bowl, a curved bench and wicker chairs"
                        }
                    ],
                    "pick": "element",
                    "button_label": "Choose"
                }
            },
        ],
        "selects": [
            {"id": "yard-type", "label": "Select Type",
             "options": ["Front Yard", "Back Yard"]},
            {"id": "maintenance", "label": "Maintenance Level",
             "options": ["Low maintenance", "Medium maintenance", "High maintenance"]},
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-landscape-boxy-before.webp",
                "The same modern house before landscaping — bare dirt, dead grass and a cracked stone path",
                "Before — unlandscaped front yard",
            ),
            (
                "img/tools/user-landscape-boxy-after.webp",
                "The same modern house landscaped — lawn, boxwood balls, round trees, stone path and water channel",
                "After — landscaped front yard",
            ),
        ],
        "prompt_template": (
            "Design this {yard-type} landscape in {style} style with "
            "{maintenance} upkeep and a {colour} palette, keeping the "
            "existing trees and the route from the house."
        ),
        "photo_preset": ("outdoor-design", "Landscape design"),
        "slider": {
            # Owner-supplied TRUE pair (25 Dec 2026), verified by direct
            # viewing: the SAME boxy modern house from the same front
            # viewpoint — bare dirt and dead grass, then lawn, boxwood
            # balls, round trees, a stone path and a water channel. The
            # cracked stone path is visible in both halves.
            "before": "img/tools/user-landscape-boxy-before.webp",
            "after": "img/tools/user-landscape-boxy-after.webp",
            "before_alt": "The same modern house before landscaping — bare dirt, dead grass and a cracked stone path",
            "after_alt": "The same modern house landscaped — lawn, boxwood balls, round trees, stone path and water channel",
            "wood_tint": False,
        },
        # Second TRUE pair (25 Dec 2026), verified by direct viewing:
        # the SAME wood-and-white house rear at dusk — plain lawn and
        # stepping stones, then formal curved boxwood and rose beds with
        # a stone path. Same patio furniture, same glass balcony.
        "extra_sliders": [
            {
                "title": "From plain lawn to a formal rose garden",
                "lead": "The same house rear at dusk: a plain lawn with stepping stones, then curved boxwood and rose beds with a stone path.",
                "before": "img/tools/user-landscape-rear-lawn-before.webp",
                "after": "img/tools/user-landscape-rear-rosegarden-after.webp",
                "before_alt": "The same house rear with a plain lawn and concrete stepping stones",
                "after_alt": "The same house rear with formal curved boxwood and rose beds and a stone path",
                "caption": "Before: plain lawn. After: formal rose garden on the same rear yard.",
            },
        ],
        "media": None,
        "capabilities": {
            "title": "What landscaping on this page covers",
            "eyebrow": "LANDSCAPING",
            "headline": "Design Your Perfect <span class=\"cap-red\">Landscape</span> from a Photo",
            "items": [
                (
                    "Front yard or back yard",
                    "Start from the yard you actually have — the entrance "
                    "and street view, or the private space behind the house.",
                ),
                (
                    "Twelve styles to compare",
                    "From Modern and Japanese to English Cottage and "
                    "Meadow, each style changes the planting, the shapes and "
                    "the mood of the same yard.",
                ),
                (
                    "Maintenance, stated up front",
                    "Choose how much upkeep you want before the planting is "
                    "planned, so the concept fits the time you have.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real landscape photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the modern rear garden — patio,
            # sofa and dining, the private space behind the house.
            # Row 2 the Scandinavian house in a birch and pine forest
            # — one of the twelve named styles, minimal planting, a
            # different mood from the same kind of yard. Row 3 the
            # wildflower meadow — plant once, minimal upkeep, the
            # low-maintenance choice. The old legacy image
            # (user-landscape-section-hedge.webp) is dropped: it is the
            # same photo as user-garden-element-plants.webp and fits no
            # row as well as these three. Only row 3 also appears
            # elsewhere on this page (Meadow style tile); rows 1 and 2
            # are unused anywhere in the file. Aspects measured with
            # PIL: all three 1.333, spread 1.000 — the near-square
            # picks (Australian, English Cottage) were swapped out so
            # the three rows display at matching heights. Full image,
            # natural aspect. Bullets drawn only from each row's own
            # copy; no new words. No captions (no figcaption in the
            # competitor rows).
            "images": [
                ("img/tools/user-landscape-geometric.webp",
                 "Modern house rear garden with a patio, outdoor sofa, dining table and a pond",
                 ""),
                ("img/tools/user-landscape-scandinavian.webp",
                 "Wood and white house in a birch and pine forest with minimal planting and a gravel and stone path",
                 ""),
                ("img/tools/user-landscape-wildflower.webp",
                 "Modern two-storey house rear with a wildflower garden, a gravel path and a fire-pit patio at dusk",
                 ""),
            ],
            "bullets": [
                ["Start from the yard you actually have",
                 "The entrance and street view",
                 "The private space behind the house"],
                ["From Modern and Japanese to English Cottage and Meadow",
                 "Each style changes the planting, the shapes and the mood",
                 "Of the same yard"],
                ["Choose how much upkeep you want",
                 "Before the planting is planned",
                 "The concept fits the time you have"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        "why": {
            "title": "Why plan the landscape before planting",
            "items": [
                (
                    "The whole yard, at once",
                    "Paths, beds, lawn and seating only work when they are "
                    "planned together, not one corner at a time.",
                ),
                (
                    "Keep the trees and drainage",
                    "Mark what already grows and where water runs, so the "
                    "new plan works with the site instead of against it.",
                ),
                (
                    "Compare two ideas on the same photo",
                    "A larger patio and a smaller seating layout look very "
                    "different on your own yard. Compare them side by side.",
                ),
                (
                    "Planting that fits your climate",
                    "A style is only a starting point — confirm climate, "
                    "mature plant sizes and soil before specifying planting.",
                ),
                (
                    "Free, no login",
                    "Upload a yard photo and try a landscape concept without "
                    "an account.",
                ),
                (
                    "A plan you can hand to a landscaper",
                    "The original photo, the concept and your notes about "
                    "ground conditions make the brief clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to plan your landscape online",
            "items": [
                (
                    "Photograph the yard",
                    "Show the boundary, grade changes, sunny areas and the "
                    "route from the house to the seating area.",
                ),
                (
                    "Pick the type, style and upkeep",
                    "Choose front or back yard, one of the ten styles, "
                    "and how much maintenance you want.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept, check it against the original "
                    "photo, and try a second style before deciding.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-garden-cottage-bloom.webp",
                    "/features/tools/garden-design",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-landscape-front-patio.webp",
                    "/use/ai-backyard-design",
                ),
                (
                    "Patio Design",
                    "A paved patio with seating, shade and a fire pit.",
                    "img/tools/user-patio-modern.webp",
                    "/features/tools/patio-design",
                ),
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-exterior-style-split.webp",
                    "/features/exterior-design",
                ),
            ],
        },
        "faq": [
            (
                "Is the landscaping tool free?",
                "Yes. Upload a yard photo and generate a landscape concept "
                "without an account or a payment.",
            ),
            (
                "What is the difference between landscaping and garden design?",
                "Landscaping plans the whole yard — paths, lawn, beds and "
                "seating. Garden design is the smaller job: planting beds, "
                "a patio and paths inside the garden itself.",
            ),
            (
                "Can I use my own yard photo?",
                "Yes — upload a photo of your yard showing the boundary, "
                "the house and the area to change, and the concept is "
                "generated from that photo.",
            ),
            (
                "What should I mark on the photo first?",
                "Existing trees, drainage paths, sunny areas and the route "
                "from the house to where people will sit.",
            ),
            (
                "Can I ask for low-maintenance planting?",
                "Yes — set the maintenance level before generating, and "
                "confirm mature plant sizes and watering needs locally.",
            ),
            (
                "Does a concept replace a site survey?",
                "No. Confirm climate, soil, drainage and mature plant sizes "
                "with a local professional before planting or paving.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your yard?",
            "body": "Upload a photo of your yard and try a landscape idea — free, no login.",
            "button": "Try Landscaping now",
        },
        "studio_link": None,
    },
    "/features/tools/garden-design": {
        "hero_title": "Design Your Dream Garden Space",
        "hero_section_title": "Garden Design AI for Ideas, Layouts, and Planting",
        "hero_accent": "Garden Design AI",
        "hero_lead": (
            "Upload a photo of your garden and design the space — garden type, style, colour, function and elements, previewed on your own plot."
        ),
        "hero_image": "img/tools/user-garden-cottage-bloom.webp",
        "hero_alt": "White cottage front garden in bloom — pink cherry blossom, hydrangeas and a stone path to the front door",
        "hero_section_image": "img/tools/user-garden-waterfall-pond.webp",
        "hero_section_alt": "Garden water feature — a stone-wall waterfall flowing into a pond with hostas and ferns",
        "panel_title": "Plan your garden",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your garden",
            "hint": "JPG, PNG or WebP. Show the beds, the patio area and the path.",
        },
        "groups": [
{
                "id": "garden-type",
                "label": "Garden Type",
                "options": [
                    "Backyard",
                    "Front Yard",
                    "Patio",
                    "Balcony",
                    "Small Garden"
                ],
                "default": "Backyard",
                "modal": {
                    "id": "garden-type-modal",
                    "title": "Garden Type",
                    "tiles": [
                        {
                            "label": "Backyard",
                            "image": "img/tools/user-garden-type-backyard.webp",
                            "alt": "Backyard with a stone path and a fire pit with flames and dark-wood Adirondack chairs at dusk"
                        },
                        {
                            "label": "Front Yard",
                            "image": "img/tools/user-garden-type-frontyard.webp",
                            "alt": "White farmhouse front at dusk with a white picket fence, a front lawn and sunflowers"
                        },
                        {
                            "label": "Patio",
                            "image": "img/tools/user-patio-firepit-dusk.webp",
                            "alt": "Elevated stone patio at dusk with a fire pit, a curved sofa, a dining table, a grill island and a vine-covered pergola with string lights"
                        },
                        {
                            "label": "Balcony",
                            "image": "img/tools/user-garden-type-balcony.webp",
                            "alt": "High-rise balcony with a glass railing, a large planter tree and a city skyline"
                        },
                        {
                            "label": "Small Garden",
                            "image": "img/tools/user-garden-walled-courtyard.webp",
                            "alt": "Walled brick courtyard with a round stone table, topiary balls and an arched gate"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
{
                "id": "design-style",
                "label": "Design Style",
                "options": [
                    "Modern",
                    "English Garden",
                    "Japanese",
                    "Mediterranean",
                    "Tropical",
                    "Cottage",
                    "Desert",
                    "Minimalist",
                    "French Garden",
                    "Bohemian",
                    "Farmhouse"
                ],
                "default": "Modern",
                "modal": {
                    "id": "garden-style-modal",
                    "title": "Design Style",
                    "tiles": [
                        {
                            "label": "Modern",
                            "image": "img/tools/user-garden-formal-modern.webp",
                            "alt": "Formal modern garden with a Japanese maple, boxwood hedges and stepping stones"
                        },
                        {
                            "label": "English Garden",
                            "image": "img/tools/user-garden-pergola-path.webp",
                            "alt": "English cottage garden at sunset with a gravel path through rose beds to an arch"
                        },
                        {
                            "label": "Japanese",
                            "image": "img/tools/user-landscape-zen.webp",
                            "alt": "Modern two-storey house rear with a Japanese zen garden and a koi pond at dusk"
                        },
                        {
                            "label": "Mediterranean",
                            "image": "img/tools/user-landscape-garden-patio.webp",
                            "alt": "Mediterranean garden patio with a wisteria pergola and terracotta"
                        },
                        {
                            "label": "Tropical",
                            "image": "img/tools/user-garden-tropical-moongate.webp",
                            "alt": "Lush tropical garden with a stone-slab path through a circular moon-gate arch"
                        },
                        {
                            "label": "Cottage",
                            "image": "img/tools/user-garden-cottage-bloom.webp",
                            "alt": "White cottage front garden in bloom with cherry blossom, hydrangeas and a stone path"
                        },
                        {
                            "label": "Desert",
                            "image": "img/tools/user-garden-desert.webp",
                            "alt": "Modern white and wood two-storey house at dusk with a desert front yard of agave, cacti, yucca and gravel"
                        },
                        {
                            "label": "Minimalist",
                            "image": "img/tools/user-gardenplan-hedge-lawn.webp",
                            "alt": "Plain lawn yard with tall hedges and a tree"
                        },
                        {
                            "label": "French Garden",
                            "image": "img/tools/user-landscape-parterre.webp",
                            "alt": "White two-storey modern house rear with a formal parterre garden at dusk"
                        },
                        {
                            "label": "Bohemian",
                            "image": "img/tools/user-garden-covered-patio.webp",
                            "alt": "Modern white two-storey house with a wood deck, string lights and a bohemian lounge at dusk"
                        },
                        {
                            "label": "Farmhouse",
                            "image": "img/tools/user-garden-farmhouse.webp",
                            "alt": "White farmhouse rear with a covered porch and a stone patio in daylight"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
{
                "id": "color-palette",
                "label": "Color Palette",
                "options": [
                    "Original",
                    "Natural Green",
                    "Soft Pastel",
                    "Warm Earth",
                    "Fresh Coastal"
                ],
                "default": "Original",
                "modal": {
                    "id": "garden-palette-modal",
                    "title": "Color Palette",
                    "tiles": [
                        {
                            "label": "Original",
                            "swatch": "linear-gradient(135deg, #ffffff 50%, #efefea 50%)"
                        },
                        {
                            "label": "Natural Green",
                            "swatch": "linear-gradient(135deg, #2D8A5E 50%, #7FB069 50%)"
                        },
                        {
                            "label": "Soft Pastel",
                            "swatch": "linear-gradient(135deg, #F4C7C3 50%, #F9E79F 50%)"
                        },
                        {
                            "label": "Warm Earth",
                            "swatch": "linear-gradient(135deg, #A67C52 50%, #D8CFC0 50%)"
                        },
                        {
                            "label": "Fresh Coastal",
                            "swatch": "linear-gradient(135deg, #7FB3D5 50%, #AED6F1 50%)"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
{
                "id": "garden-function",
                "label": "Garden Function",
                "options": [
                    "Relaxing",
                    "Entertainment",
                    "Dining",
                    "Privacy",
                    "Low Maintenance",
                    "Pet-Friendly"
                ],
                "default": "Relaxing",
                "modal": {
                    "id": "garden-function-modal",
                    "title": "Garden Function",
                    "tiles": [
                        {
                            "label": "Relaxing",
                            "image": "img/tools/user-garden-eggchair.webp",
                            "alt": "Garden corner with a hanging egg chair under a tree"
                        },
                        {
                            "label": "Entertainment",
                            "image": "img/tools/user-patio-covered-fireplace.webp",
                            "alt": "Covered patio with a lit stone fireplace and TV and a wicker sectional"
                        },
                        {
                            "label": "Dining",
                            "image": "img/tools/user-landscape-dining-patio.webp",
                            "alt": "Outdoor dining table set with red flowers, plates and candles on a stone patio"
                        },
                        {
                            "label": "Privacy",
                            "image": "img/tools/user-fence-hedge-corridor.webp",
                            "alt": "Hedge-walled garden corridor with a stone path and a wood gate"
                        },
                        {
                            "label": "Low Maintenance",
                            "image": "img/tools/user-garden-low-maintenance.webp",
                            "alt": "Minimalist beige stucco house with a gravel patio, a bistro table and two black chairs, terracotta pots"
                        },
                        {
                            "label": "Pet-Friendly",
                            "image": "img/tools/user-garden-pet-friendly.webp",
                            "alt": "Landscaped backyard garden with a stepping-stone path and a dog on the lawn"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
{
                "id": "elements",
                "label": "Elements",
                "options": [
                    "Plants",
                    "Flowers",
                    "Shrubs",
                    "Trees",
                    "Ground Cover",
                    "Potted Plants",
                    "Pathway",
                    "Garden Bed",
                    "Rocks",
                    "Fence",
                    "Water Feature",
                    "Seating",
                    "Fire Pit",
                ],
                "default": "None",
                "modal": {
                    "id": "garden-elements-modal",
                    "title": "Elements",
                    "tiles": [
                        {
                            "label": "Plants",
                            "image": "img/tools/user-gardenplan-raised-beds.webp",
                            "alt": "Backyard vegetable and flower garden with raised wooden beds and gravel paths"
                        },
                        {
                            "label": "Flowers",
                            "image": "img/tools/user-garden-elements-flowers.webp",
                            "alt": "Flower-bed close-up with white hydrangeas and red azaleas"
                        },
                        {
                            "label": "Shrubs",
                            "image": "img/tools/user-garden-elements-shrubs.webp",
                            "alt": "Manicured lawn with a tall arborvitae hedge wall and a curved shrub bed"
                        },
                        {
                            "label": "Trees",
                            "image": "img/tools/user-garden-elements-trees.webp",
                            "alt": "Red Japanese maple in autumn foliage, close-up"
                        },
                        {
                            "label": "Ground Cover",
                            "image": "img/tools/user-garden-elements-groundcover.webp",
                            "alt": "Sedum succulent groundcover, close-up"
                        },
                        {
                            "label": "Potted Plants",
                            "image": "img/tools/user-gardenplan-planters-patio.webp",
                            "alt": "Terracotta and stone planters with boxwood and flowers on a stone patio"
                        },
                        {
                            "label": "Pathway",
                            "image": "img/tools/user-garden-elements-pathway.webp",
                            "alt": "Garden path at dusk to a pergola patio, curved flagstone with lit bollards and fire-pit seating"
                        },
                        {
                            "label": "Garden Bed",
                            "image": "img/tools/user-gardenland-planters.webp",
                            "alt": "Two weathered-wood raised planter boxes with flowers by a terracotta wall"
                        },
                        {
                            "label": "Rocks",
                            "image": "img/tools/user-garden-elements-rocks.webp",
                            "alt": "Large grey boulder in a garden bed, close-up"
                        },
                        {
                            "label": "Fence",
                            "image": "img/tools/user-garden-elements-fence.webp",
                            "alt": "Small walled courtyard enclosed by light wood slat fence panels with planters and daybeds"
                        },
                        {
                            "label": "Water Feature",
                            "image": "img/tools/user-garden-waterfall-pond.webp",
                            "alt": "Stone waterfall wall flowing into a pond with hostas and ferns"
                        },
                        {
                            "label": "Seating",
                            "image": "img/tools/user-garden-elements-seating.webp",
                            "alt": "Single cream cushioned outdoor lounge chair on a patio with potted plants"
                        },
                        {
                            "label": "Fire Pit",
                            "image": "img/tools/user-garden-elements-firepit.webp",
                            "alt": "Garden fire-pit nook at dusk with a round concrete bowl, a curved bench and wicker chairs"
                        },
                    ],
                    "pick": "element",
                    "button_label": "Choose"
                }
            }
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-garden-cottage-bloom.webp",
                "White cottage front garden in bloom — pink cherry blossom, hydrangeas and a stone path to the front door",
                "Cottage garden in bloom",
            ),
            (
                "img/tools/user-garden-formal-modern.webp",
                "Formal modern garden with a Japanese maple, boxwood hedges, concrete planters and a stepping-stone path",
                "Formal modern garden",
            ),
        ],
        "prompt_template": (
            "Design this {garden-type} garden in {design-style} style "
            "with a {color-palette} palette, for {garden-function}, "
            "with {elements}, keeping the visible boundary and "
            "the path to the door."
        ),
        "photo_preset": ("outdoor-design", "Garden planner"),
        "slider": {
            # TRUE pair (25 Dec 2026), verified by direct viewing
            # 2026-12-26: the SAME narrow side yard — cracked path and
            # weeds, then the same yard landscaped with a stone path,
            # boxwood, a deck platform, a water channel and a sofa. Same
            # house siding, window, fences. The BEFORE is an earlier owner
            # image (not one of the 217); the AFTER is 184198 from the
            # 217 batch. This fills the competitor's Garden slider.
            "before": "img/tools/user-garden-sideyard-before.webp",
            "after": "img/tools/user-gardenplan-sideyard-deck.webp",
            "before_alt": "Neglected narrow side yard with a cracked concrete path and weeds, before landscaping",
            "after_alt": "The same side yard landscaped — a stone path, boxwood, a deck platform, a water channel and a sofa",
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What garden design on this page covers",
            "eyebrow": "GARDEN DESIGN",
            "headline": "Design Your Dream <span class=\"cap-red\">Garden</span> Space",
            "items": [
                (
                    "Planting beds that fit",
                    "Arrange beds inside the visible boundary, with room to "
                    "reach every plant without stepping on the soil.",
                ),
                (
                    "A patio to sit on",
                    "Place a paved patio with a table and shade, and keep a "
                    "clear route to the door.",
                ),
                (
                    "Paths that connect",
                    "Link the door, the patio and the beds with paths that "
                    "stay clear of the main planting.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real garden photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the small walled garden — raised
            # beds and potted plants inside the boundary, a central
            # path to reach every plant. Row 2 the vine-covered porch
            # patio — wicker seating and a swing in the shade, a stone
            # path to the door. Row 3 the Japanese house and zen
            # garden — a stepping-stone path linking the garden to the
            # house, clear of the planting. The two old legacy images
            # are dropped: user-garden-section-courtyard.webp is the
            # same photo as user-garden-element-planters.webp (a patio,
            # not beds) and user-garden-section-flowers.webp is the
            # same photo as user-garden-element-flowers.webp (a
            # close-up, no boundary or path). All three row images are
            # unused anywhere else in the file — no overlaps. Aspects
            # measured with PIL: all three 1.333, spread 1.000 — the
            # near-square and portrait picks (element-plants 1.040,
            # rustic 0.750) were swapped out so the three rows display
            # at matching heights. Full image, natural aspect. Bullets
            # drawn only from each row's own copy; no new words. No
            # captions (no figcaption in the competitor rows).
            "images": [
                ("img/tools/user-garden-element-potted.webp",
                 "Small walled garden with raised beds, potted plants and a path to a seating nook",
                 ""),
                ("img/tools/user-garden-mediterranean.webp",
                 "Vine-covered porch patio with wicker seating, a swing and a stone path to the door",
                 ""),
                ("img/tools/user-garden-japanese.webp",
                 "Japanese house with a zen garden, raked gravel and a stepping-stone path to the deck",
                 ""),
            ],
            "bullets": [
                ["Arrange beds inside the visible boundary",
                 "With room to reach every plant",
                 "Without stepping on the soil"],
                ["Place a paved patio",
                 "With a table and shade",
                 "Keep a clear route to the door"],
                ["Link the door, the patio and the beds",
                 "With paths",
                 "That stay clear of the main planting"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        "why": {
            "title": "Why plan the garden before planting",
            "items": [
                (
                    "Beds, patio and paths together",
                    "A bed in the wrong place blocks the path; a patio in "
                    "the wrong place gets no sun. Plan them together.",
                ),
                (
                    "Planting you can keep up with",
                    "Choose the upkeep first — low maintenance, seasonal "
                    "colour or edibles — and the planting follows.",
                ),
                (
                    "The boundary stays visible",
                    "The plan keeps the garden inside its real boundary, so "
                    "nothing is drawn where it cannot grow.",
                ),
                (
                    "Compare two styles on the same photo",
                    "Cottage planting and a modern layout look very "
                    "different on your own garden. Try both.",
                ),
                (
                    "Free, no login",
                    "Upload a garden photo and try a planting concept "
                    "without an account.",
                ),
                (
                    "A list you can shop from",
                    "The concept and your notes about sun, soil and water "
                    "make a clear list for the nursery.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your garden online",
            "items": [
                (
                    "Photograph the garden",
                    "Show the beds, the patio area, the path and the "
                    "boundary in one photo.",
                ),
                (
                    "Pick the focus, style and planting",
                    "Choose beds, patio or paths first, then the style and "
                    "the kind of planting you want.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo before buying plants or paving.",
                ),
            ],
        },
        # Garden styles to try (25 Dec 2026, owner images): six single
        # garden photos, each a different garden — never pairs.
        "styles": {
            "title": "Garden styles to try",
            "tiles": [
                ("img/tools/user-garden-formal-modern.webp", "Formal modern",
                 "Formal modern garden with a Japanese maple, boxwood hedges, concrete planters and a stepping-stone path"),
                ("img/tools/user-garden-tropical-moongate.webp", "Tropical",
                 "Lush tropical garden with a stone-slab path through a circular vine-covered wooden moon-gate arch"),
                ("img/tools/user-garden-pergola-path.webp", "Pergola path",
                 "English cottage garden at sunset with a gravel path through rose beds to a rose-covered arch and gate"),
                ("img/tools/user-garden-walled-courtyard.webp", "Walled courtyard",
                 "Walled brick courtyard garden with a round table, wicker chairs, an arched wooden gate and ivy walls"),
                ("img/tools/user-garden-eggchair.webp", "Garden seating corner",
                 "Garden corner with a hanging egg chair under a tree, a small wooden table and a flagstone patio"),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscaping",
                    "Plan paths and planting for the whole front or back yard.",
                    "img/tools/user-garden-rear-palms.webp",
                    "/features/landscaping",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-garden-small-patio.webp",
                    "/use/ai-backyard-design",
                ),
                (
                    "Patio Design",
                    "A paved patio with seating, shade and a fire pit.",
                    "img/tools/user-garden-covered-patio.webp",
                    "/features/tools/patio-design",
                ),
                (
                    "Deck Design",
                    "Plan a deck with a board material and a railing style.",
                    "img/tools/user-garden-explore-courtyard.webp",
                    "/features/tools/deck-design",
                ),
            ],
        },
        "faq": [
            (
                "Is garden design free?",
                "Yes. Upload a garden photo and generate a planting concept "
                "without an account or a payment.",
            ),
            (
                "How is garden design different from landscaping?",
                "Landscaping plans the whole yard. Garden design is the "
                "smaller job inside it: planting beds, a patio and paths.",
            ),
            (
                "Can I use my own garden photo?",
                "Yes — upload a photo of your garden showing the beds, "
                "the patio area and the path, and the concept is generated "
                "from that photo.",
            ),
            (
                "What photo works best?",
                "One photo showing the beds, the patio area, the path and "
                "the boundary, taken in daylight.",
            ),
            (
                "Can I ask for herbs or edible planting?",
                "Yes — pick herbs and edibles as the planting type, and "
                "check sun and watering needs for each plant locally.",
            ),
            (
                "Does a concept replace local advice?",
                "No. Confirm climate, soil, drainage and mature plant "
                "sizes with a local nursery before planting.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your garden?",
            "body": "Upload a photo of your garden and try a planting idea — free, no login.",
            "button": "Try Garden Design now",
        },
        "studio_link": None,
    },
    "/use/ai-backyard-design": {
        "hero_title": "Design Your Dream Backyard Space",
        "hero_section_title": "Design Your Backyard with AI",
        "hero_accent": "Design Your Backyard",
        "hero_lead": (
            "Upload a photo of your backyard and design the space — seating, dining, a fire pit and planting, previewed on your own yard."
        ),
        "hero_image": "img/tools/user-backyard-firepit-patio.webp",
        "hero_alt": "Modern single-storey house with a large stone patio, round fire pit, curved sectional and dining table at dusk",
        "hero_section_image": "img/tools/user-backyard-firepit-sunset.webp",
        "hero_section_alt": "Modern concrete house backyard patio at sunset with a round stone fire-pit bowl, sectional sofas and a dining set under a pergola",
        "panel_title": "Plan your backyard",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your backyard",
            "hint": "JPG, PNG or WebP. Show the back door, the trees and the seating area.",
        },
        "groups": [
            {
                "id": "use",
                "label": "Backyard use",
                "options": [
                    "Seating area", "Dining patio", "Play lawn",
                    "Fire pit corner", "Vegetable beds",
                ],
                "default": "Seating area",
            },
            {
                "id": "style",
                "label": "Backyard style",
                "tiles": True,
                "options": [
                    {"label": "Countryside", "image": "img/tools/user-backyard-countryside.webp", "alt": "Cottage garden with a stone path, a waterfall pond and a stone and timber cottage in autumn"},
                    {"label": "Classic", "image": "img/tools/user-garden-formal-fountain.webp", "alt": "White farmhouse rear with a covered porch, a formal garden, a fountain and symmetrical boxwood beds"},
                    {"label": "Cozy Space", "image": "img/tools/user-landscape-brick-courtyard.webp", "alt": "Red-brick rear courtyard at dusk with a fire-pit lounge, string lights and outdoor sofas"},
                    {"label": "Geometric Beds", "image": "img/tools/user-landscape-fountain-parterre.webp", "alt": "Formal parterre garden with a central white fountain and white roses at dusk"},
                    {"label": "Modern", "image": "img/tools/user-backyard-modern.webp", "alt": "Modern white two-storey house rear with a reflecting pool, minimalist planting and a sofa at dusk"},
                    {"label": "Contemporary", "image": "img/tools/user-backyard-contemporary.webp", "alt": "Modern two-storey house rear with a pool waterfall, a pergola, cypress trees and a blue pool glow at dusk"},
                    {"label": "Luxury", "image": "img/tools/user-exterior-mansion-fountain.webp", "alt": "Modern luxury mansion at dusk with a three-tier fountain, a paver court, palms and landscaping"},
                ],
                "default": "Modern",
                "modal": None,
            },
            {
                "id": "elements",
                "label": "Backyard elements",
                "options": [
                    "Deck",
                    "Pergola",
                    "Fire Pit",
                    "Planting",
                    "Path Lighting"
                ],
                "default": "Deck",
                "modal": {
                    "id": "backyard-elements-modal",
                    "title": "Backyard Elements",
                    "tiles": [
                        {
                            "label": "Deck",
                            "image": "img/tools/user-backyard-timber-deck.webp",
                            "alt": "Wood-clad house rear with a large timber deck, dining and fire pit"
                        },
                        {
                            "label": "Pergola",
                            "image": "img/tools/user-backyard-pergola-firebowl.webp",
                            "alt": "Wooden pergola patio with a fire bowl and sofas at dusk"
                        },
                        {
                            "label": "Fire Pit",
                            "image": "img/tools/user-backyard-brick-patio.webp",
                            "alt": "Brick herringbone patio with a fire pit, pergola and grill in the evening"
                        },
                        {
                            "label": "Planting",
                            "image": "img/tools/user-backyard-planters-terrace.webp",
                            "alt": "Terracotta stucco terrace close-up with potted plants"
                        },
                        {
                            "label": "Path Lighting",
                            "image": "img/tools/user-backyard-path-lighting.webp",
                            "alt": "White pergola with vines and string lights, ground view"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-backyard-firepit-patio.webp",
                "Modern single-storey house with a large stone patio, round fire pit, curved sectional and dining table at dusk",
                "Backyard patio with a fire pit",
            ),
            (
                "img/tools/user-backyard-brick-patio.webp",
                "Brick herringbone patio with a fire pit, curved sofa, pergola with string lights and an outdoor-kitchen grill",
                "Brick patio with a fire pit",
            ),
            (
                "img/tools/user-backyard-lagoon-pool.webp",
                "Tropical lagoon pool with a rock waterfall and palms",
                "Lagoon pool with a waterfall",
            ),
        ],
        "prompt_template": (
            "Design this backyard for {use} in {style} style with {elements}, "
            "keeping the trees, the drainage and a clear route from "
            "the back door."
        ),
        "photo_preset": ("outdoor-design", "Backyard design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What backyard design on this page covers",
            "eyebrow": "BACKYARD DESIGN",
            "headline": "Design Your Dream <span class=\"cap-red\">Backyard</span> Space",
            "items": [
                (
                    "Seating out of the main path",
                    "Place seating where people can sit without blocking "
                    "the route from the back door.",
                ),
                (
                    "A deck or patio that fits",
                    "Try a deck or patio sized to the yard, with shade "
                    "where the sun actually falls.",
                ),
                (
                    "Planting and shade, noted honestly",
                    "Keep existing trees, note where shade moves during the "
                    "day, and place new planting around them.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real backyard photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the modern house rear at dusk —
            # a stone path through the flower beds to the patio, the
            # sofa seating set to the side of the path. Row 2 the
            # large timber deck — dining, lounge and fire bowl sized
            # to the yard, shade from the house and trees. Row 3 the
            # terracotta pots on a tiled terrace — planting placed
            # around the house in dappled tree shade. The two old
            # legacy images are dropped: user-patio-aerial-night.webp
            # is a patio photo (it now serves the patio page's row 1)
            # and user-backyard-pool-sunset.webp is the same photo as
            # user-backyard-luxury.webp (a pool, not seating or a
            # deck). All three row images also appear as small tiles
            # on this page (row 1 explore card, rows 2 and 3 element
            # tiles; row 3 also an explore card). Aspects measured
            # with PIL: 1.333, 1.500, 1.333 — spread 1.125, within
            # the +/-15% rule, so the three rows display at similar
            # heights; the square and portrait picks (classic 1.004,
            # cozy 0.750) were swapped out. Full image, natural
            # aspect. Bullets drawn only from each row's own copy; no
            # new words. No captions (no figcaption in the competitor
            # rows).
            "images": [
                ("img/tools/user-backyard-rear-garden.webp",
                 "Modern house rear at dusk with a stone path through flower beds, a rose arch and patio seating",
                 ""),
                ("img/tools/user-backyard-timber-deck.webp",
                 "Large timber deck with a dining table, lounge seating and a fire bowl beside a wood-clad house",
                 ""),
                ("img/tools/user-backyard-planters-terrace.webp",
                 "Terracotta pots with lush plants on a tiled terrace in dappled tree shade",
                 ""),
            ],
            "bullets": [
                ["Place seating where people can sit",
                 "Without blocking the route",
                 "From the back door"],
                ["Try a deck or patio sized to the yard",
                 "With shade",
                 "Where the sun actually falls"],
                ["Keep existing trees",
                 "Note where shade moves during the day",
                 "Place new planting around them"],
            ],
            "icons": ["sparkle", "palette", "scan"],
        },
        "why": {
            "title": "Why plan the backyard before building",
            "items": [
                (
                    "The route from the door comes first",
                    "Everything else — seating, deck, planting — is placed "
                    "around the path people actually walk.",
                ),
                (
                    "Shade moves during the day",
                    "Note where shade falls morning and afternoon before "
                    "deciding where to sit.",
                ),
                (
                    "Trees and drainage stay",
                    "Mark them on the photo so the new plan works around "
                    "them instead of removing them.",
                ),
                (
                    "Compare a larger patio with a smaller one",
                    "Both fit the same yard on paper. On your own photo, "
                    "the difference is obvious.",
                ),
                (
                    "Free, no login",
                    "Upload a backyard photo and try a seating concept "
                    "without an account.",
                ),
                (
                    "A brief a builder can use",
                    "The original photo, the concept and your notes about "
                    "trees and drainage make the scope clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your backyard online",
            "items": [
                (
                    "Photograph the backyard",
                    "Show the back door, the trees, the drainage and where "
                    "people already sit.",
                ),
                (
                    "Pick the use, style and elements",
                    "Choose what the yard is for, the style, and whether "
                    "you want a deck, a pergola or a fire pit.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo, including the route from the door.",
                ),
            ],
        },
        # Backyard design ideas (competitor carousel, 25 Dec 2026, owner
        # images): six cards, each a different backyard idea — never pairs.
        # The five old-build extra tiles follow them in the same grid.
        "styles": {
            "title": "Backyard design ideas",
            "tiles": [
                ("img/tools/user-exterior-entry-lavender.webp", "Lit Stone Walkway",
                 "Stone steps with lavender beds on both sides leading to a lit stone-clad entrance at dusk"),
                ("img/tools/user-patio-firepit-closeup.webp", "Circular Fire Pit Patio",
                 "Round stone fire pit close-up with a sofa and flagstone at dusk"),
                ("img/tools/user-pool-pond-garden.webp", "Naturalistic Path",
                 "Modern white house with a stone-step path through lavender and ornamental grasses beside a pond and waterfall at dusk"),
                ("img/tools/user-gardenland-patio-eggchair.webp", "Zen Deck Lounge",
                 "Outdoor sofa with cushions, a round stone coffee table, an olive tree and a wicker egg chair at golden hour"),
                ("img/tools/user-deck-night.webp", "Pergola Lounge & Fire Pit",
                 "Large wood deck at night with a pergola, string lights, a lounge sofa, a round stone fire pit and a gazebo"),
                ("img/tools/user-patio-modern-chaise.webp", "Indoor-Outdoor Flow",
                 "Modern white house with sliding glass doors open to a patio, a chaise daybed and an olive tree"),
                ("img/tools/user-backyard-brick-patio.webp", "Brick patio with fire pit",
                 "Brick herringbone patio with a fire pit, curved sofa, pergola with string lights and an outdoor-kitchen grill"),
                ("img/tools/user-backyard-kitchen-dusk.webp", "Outdoor kitchen at dusk",
                 "Backyard patio with an outdoor kitchen, two grills, a lounge and string lights at dusk"),
                ("img/tools/user-backyard-pergola-firebowl.webp", "Pergola with fire bowl",
                 "Wooden pergola patio with a round concrete fire bowl, sofas and string lights at dusk"),
                ("img/tools/user-backyard-timber-deck.webp", "Timber deck",
                 "Wood-clad house rear with a large timber deck, dining table, sectional, round fire pit and lawn"),
                ("img/tools/user-backyard-kitchen-island.webp", "Stone outdoor kitchen",
                 "Outdoor kitchen with a stone island, steel grill and fridge, on a stone patio with string lights at dusk"),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscaping",
                    "Plan paths and planting for the whole front or back yard.",
                    "img/tools/user-backyard-rear-garden.webp",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-backyard-planters-terrace.webp",
                    "/features/tools/garden-design",
                ),
                (
                    "Patio Design",
                    "A paved patio with seating, shade and a fire pit.",
                    "img/tools/user-backyard-pergola-patio.webp",
                    "/features/tools/patio-design",
                ),
                (
                    "Pool Design",
                    "Plan a pool with a deck, a pergola and planting.",
                    "img/tools/user-pool-dusk.webp",
                    "/features/tools/pool-design",
                ),
            ],
        },
        "faq": [
            (
                "Is backyard design free?",
                "Yes. Upload a backyard photo and generate a seating "
                "concept without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The back door, existing trees, drainage and the area "
                "where people sit, in one daylight photo.",
            ),
            (
                "Can I use my own backyard photo?",
                "Yes — upload a photo of your backyard showing the back "
                "door, the trees and the seating area, and the concept is "
                "generated from that photo.",
            ),
            (
                "Can I plan a fire pit or a vegetable bed?",
                "Yes — pick the use first, and check local rules for fire "
                "features and the sun the beds will get.",
            ),
            (
                "Does the concept check drainage or load limits?",
                "No. Confirm drainage, ground conditions and any load or "
                "railing requirements before building anything heavy.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your backyard?",
            "body": "Upload a photo of your backyard and try a seating idea — free, no login.",
            "button": "Try Backyard Design now",
        },
        "studio_link": None,
    },
    "/features/home-addition": {
        "hero_title": "See a home addition on your own house first",
        "hero_lead": (
            "Use an exterior photo and a measured brief to compare a room "
            "extension, a covered terrace, a garage or an added storey — "
            "before talking to a builder. Free, no login, no signup. The "
            "photo below shows a house under construction, with the timber "
            "roof frame and concrete structure visible: an addition is "
            "building work, and the concept should be checked the same way."
        ),
        "hero_image": "img/hero-construction.webp",
        "hero_alt": "House under construction with exposed timber roof trusses and concrete frame",
        "hero_section_image": "img/tools/exterior-old-house-renovation.jpg",
        "hero_section_alt": "Old house under renovation",
        "badges": ["Free Trial", "AI Powered", "Professional Quality"],
        "panel_title": "Visualise your home addition",
        "tabs": None,
        "upload": {
            "label": "Upload an exterior photo of your house",
            "hint": "JPG, PNG or WebP. Show the wall where the addition would join.",
        },
        "groups": [
            {
                "id": "addition-type",
                "label": "Addition type",
                "options": [
                    "Room extension", "Added storey", "Garage",
                    "Covered porch", "Covered terrace",
                ],
                "default": "Room extension",
            },
            {
                "id": "position",
                "label": "Position",
                "options": ["Side", "Rear", "Above"],
                "default": "Rear",
            },
            {
                "id": "material",
                "label": "Material",
                "options": [
                    "Match existing", "Timber cladding", "Rendered",
                    "Brick",
                ],
                "default": "Match existing",
            },
        ],
        "selects": [
            {
                "id": "scope",
                "label": "Addition scope",
                "options": [
                    "Single option", "Compare two options",
                ],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Visualise a {addition-type} at the {position} of this house in "
            "{material}, connected to the existing roofline, keeping the "
            "windows, doors and ground level visible."
        ),
        "photo_preset": ("outdoor-design", "Home addition"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the home addition visualiser does",
            "eyebrow": "HOME ADDITION",
            "headline": "See a home <span class=\"cap-red\">addition</span> on your own house first",
            "items": [
                (
                    "Compare addition types",
                    "A room extension, an added storey, a garage or a "
                    "covered terrace each meet the house differently. "
                    "Compare them on the same photo.",
                ),
                (
                    "Keep the connection visible",
                    "The concept keeps the wall where the addition joins, "
                    "the existing roof height and the windows that must "
                    "remain.",
                ),
                (
                    "Check the street view too",
                    "An addition changes the elevation as well as the plan. "
                    "Check both before deciding.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # No row images (Dec 2026): this page has no own images
            # at all — its hero is img/hero-construction.webp and its
            # hero-section image is the old-house renovation photo,
            # and every explore card reuses other pages' images. All
            # three rows use the shared placeholder (below) rather than
            # borrowing another section's photo. Bullets drawn only
            # from each row's own copy; no new words.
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
            "bullets": [
                ["A room extension, an added storey, a garage or a covered terrace",
                 "Each meet the house differently",
                 "Compare them on the same photo"],
                ["The concept keeps the wall where the addition joins",
                 "The existing roof height",
                 "The windows that must remain"],
                ["An addition changes the elevation as well as the plan",
                 "Check both",
                 "Before deciding"],
            ],
            "icons": ["scan", "sparkle", "scan"],
        },
        "why": {
            "title": "Why visualise an addition before building",
            "items": [
                (
                    "The roofline tells the truth",
                    "An addition that ignores the existing roof looks wrong "
                    "from the street. See it on your own house first.",
                ),
                (
                    "Measure the connection",
                    "Record the eaves height, the floor level and where the "
                    "wall meets the new volume before generating.",
                ),
                (
                    "Two options beat one guess",
                    "Compare two positions or two types on the same photo "
                    "and keep the one that fits the house.",
                ),
                (
                    "Structure is a separate check",
                    "A concept shows appearance only. A qualified "
                    "professional must check structure, setbacks, drainage "
                    "and approvals.",
                ),
                (
                    "Free, no login",
                    "Upload an exterior photo and try an addition concept "
                    "without an account.",
                ),
                (
                    "A brief for the technical review",
                    "The site dimensions and the preferred concept, side by "
                    "side, are what a professional needs to review.",
                ),
            ],
        },
        "steps": {
            "title": "How to visualise a home addition online",
            "items": [
                (
                    "Photograph the connection",
                    "Take a level photo of the wall where the addition would "
                    "join, showing the roof height, windows, doors and "
                    "ground level.",
                ),
                (
                    "Describe a single option",
                    "Choose the addition type and position, with approximate "
                    "dimensions and the features to preserve.",
                ),
                (
                    "Compare and prepare a review",
                    "Check where the added volume meets the existing house, "
                    "then take the concept and measurements to a "
                    "professional.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Exterior Renovator",
                    "Try a new facade style on a photo of your house.",
                    "img/real-photos/luxury-modern-villa-pool-multi-level-cutaway.jpg",
                    "/features/tools/exterior-renovator",
                ),
                (
                    "Floor Plan Editor",
                    "Draw the addition at a measured scale and export a plan.",
                    "img/collections/house-design-plan.webp",
                    "/features/floor-plan-editor",
                ),
                (
                    "3D Room Planner",
                    "Arrange furniture inside the new room before building it.",
                    "img/build-stage-1.webp",
                    "/features/room-planner",
                ),
            ],
        },
        "faq": [
            (
                "Is the home addition visualiser free?",
                "Yes. Upload an exterior photo and generate an addition "
                "concept without an account or a payment.",
            ),
            (
                "What is the Home Addition Visualizer studio tool?",
                "It is the studio version of this page: describe the "
                "addition and the existing architecture to preserve, and "
                "compare the visual change. Open it from the button below.",
            ),
            (
                "Does a concept confirm the addition can be built?",
                "No. Use the preview to discuss appearance. A qualified "
                "professional should verify structure, permissions and "
                "drainage.",
            ),
            (
                "What measurements should I record first?",
                "The height of the existing eaves and floor, where the wall "
                "meets the new volume, and which windows and doors must remain.",
            ),
            (
                "Can I compare two addition options?",
                "Yes — generate one option, then a second with a different "
                "type or position, and compare both against the same photo.",
            ),
            (
                "What happens after I press Generate?",
                "You get a concept of the addition on your own photo to "
                "compare with the original. Check it against your "
                "measurements, then have a qualified professional review "
                "structure, setbacks and approvals before building.",
            ),
        ],
        "cta": {
            "title": "Ready to see an addition on your house?",
            "body": "Upload an exterior photo and try an addition concept — free, no login.",
            "button": "Try Home Addition now",
        },
        "studio_link": "/home-addition-visualizer",
    },
    "/features/garden-landscape-design": {
        # Garden & Landscape page (section 4/5 companion). Owner images,
        # 25 Dec 2026. Single images only — no true pair, so slider None.
        "hero_title": "Design a garden and landscape that fit the same plot",
        "hero_lead": (
            "Start from a photo of your garden and plan the planting, the "
            "patio and the paths together — the house, the boundary and the "
            "route to the door stay as they are."
        ),
        "hero_image": "img/tools/user-gardenland-waterfall.webp",
        "hero_alt": "Lush garden patio with an outdoor sofa, wicker egg chair, round stone coffee table and a stepping-stone path at golden hour",
        "hero_section_image": "img/tools/user-gardenland-waterfall.webp",
        "hero_section_alt": "Stone waterfall wall fountain with a sheet of water falling into a round stone basin, ferns and hostas around it",
        "panel_title": "Plan your garden and landscape",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your garden",
            "hint": "JPG, PNG or WebP. Show the beds, the patio area and the path.",
        },
        "groups": [
            {"id": "focus", "label": "Design focus",
             "options": ["Paths", "Planting", "Patio", "Whole Garden"],
             "default": "Whole Garden"},
            {"id": "style", "label": "Garden style",
             "options": ["Modern", "Cottage", "Mediterranean", "Japanese", "Minimalist"],
             "default": "Modern"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-gardenland-patio-eggchair.webp",
                "Lush garden patio with an outdoor sofa, wicker egg chair, round stone coffee table and a stepping-stone path at golden hour",
                "Garden patio with an egg chair",
            ),
        ],
        "prompt_template": (
            "Design this garden and landscape with a {focus} focus in "
            "{style} style, keeping the house, the boundary and the path "
            "to the door."
        ),
        "photo_preset": ("outdoor-design", "Landscape design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What garden and landscape design on this page covers",
            "eyebrow": "GARDEN AND LANDSCAPE",
            "headline": "Design a <span class=\"cap-red\">garden</span> and landscape that fit",
            "items": [
                (
                    "Garden and landscape together",
                    "Plan the planting, the patio and the paths as one "
                    "design, so nothing is drawn where it cannot grow.",
                ),
                (
                    "Paths that connect",
                    "Link the door, the patio and the beds with paths that "
                    "stay clear of the main planting.",
                ),
                (
                    "The boundary stays visible",
                    "The plan keeps the garden inside its real boundary, so "
                    "the design fits the plot you actually have.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real garden-and-landscape photo per row (Dec 2026,
            # alternating image+text rows). Row 1 the stone bench
            # seating on a stone patio with planting behind — patio
            # and planting planned as one design. Row 2 the modern
            # house rear at dusk — a stone-slab path linking the patio
            # to the beds, clear of the planting. Row 3 the two raised
            # planter boxes against the terracotta wall — planting
            # kept inside the real boundary. All three also appear as
            # small tiles elsewhere: row 1 is an explore card here and
            # the same photo as user-patio-seating-wall.webp, row 2 is
            # an explore card here, row 3 is a Garden Bed element tile
            # on the landscaping and garden-design pages. Aspects
            # measured with PIL: all three 1.333, spread 1.000 — the
            # portrait eggchair (0.750) and the wide small-yard
            # (1.608) were swapped out so the three rows display at
            # matching heights. Full image, natural aspect. Bullets
            # drawn only from each row's own copy; no new words. No
            # captions (no figcaption in the competitor rows).
            "images": [
                ("img/tools/user-gardenland-bench.webp",
                 "Stone bench seating with cushions on a stone patio, planting behind",
                 ""),
                ("img/tools/user-gardenland-rear-garden.webp",
                 "Modern house rear at dusk with a stone-slab path through flower beds, raised beds and patio seating",
                 ""),
                ("img/tools/user-gardenland-planters.webp",
                 "Two weathered-wood raised planter boxes with flowers against a terracotta wall",
                 ""),
            ],
            "bullets": [
                ["Plan the planting, the patio and the paths",
                 "As one design",
                 "So nothing is drawn where it cannot grow"],
                ["Link the door, the patio and the beds",
                 "With paths",
                 "That stay clear of the main planting"],
                ["The plan keeps the garden inside its real boundary",
                 "So the design fits the plot",
                 "You actually have"],
            ],
            "icons": ["palette", "scan", "scan"],
        },
        "why": {
            "title": "Why plan the garden and landscape together",
            "items": [
                (
                    "Beds, patio and paths together",
                    "A bed in the wrong place blocks the path; a patio in "
                    "the wrong place gets no sun. Plan them together.",
                ),
                (
                    "Planting you can keep up with",
                    "Choose the upkeep first and the planting follows — "
                    "low maintenance, seasonal colour or edibles.",
                ),
                (
                    "Compare two styles on the same photo",
                    "Cottage planting and a modern layout look very "
                    "different on your own garden. Try both.",
                ),
                (
                    "Water where it belongs",
                    "A pond or a waterfall needs a level spot and a route "
                    "for overflow. Place it on the plan first.",
                ),
                (
                    "A list you can shop from",
                    "The concept and your notes about sun, soil and water "
                    "make a clear list for the nursery.",
                ),
                (
                    "Part of the whole yard",
                    "When the garden works, open the landscaping tool and "
                    "see it with the paths, lawn and seating around it.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your garden and landscape online",
            "items": [
                (
                    "Photograph the garden",
                    "Show the beds, the patio area, the path and the "
                    "boundary in one photo.",
                ),
                (
                    "Pick the focus and the style",
                    "Choose paths, planting or the whole garden first, then "
                    "the style that fits the house.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo before buying plants or paving.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscape Design",
                    "Plan paths and planting for the whole front or back yard.",
                    "img/tools/user-gardenland-rear-garden.webp",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-gardenland-bench.webp",
                    "/features/tools/garden-design",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-gardenland-small-yard.webp",
                    "/use/ai-backyard-design",
                ),
            ],
        },
        "faq": [
            (
                "Is garden and landscape design free?",
                "Yes. Upload a garden photo and generate a concept without "
                "an account or a payment.",
            ),
            (
                "How is this different from landscaping?",
                "Landscaping plans the whole yard. This page is the garden "
                "inside it: planting beds, a patio, paths and water.",
            ),
            (
                "Can I use my own garden photo?",
                "Yes — upload a photo of your garden showing the beds, the "
                "patio area and the path.",
            ),
            (
                "What photo works best?",
                "One photo showing the beds, the patio area, the path and "
                "the boundary, taken in daylight.",
            ),
            (
                "Can I ask for a water feature?",
                "Yes — describe the pond or waterfall in the panel notes, "
                "and check level ground and overflow before building.",
            ),
            (
                "Does a concept replace local advice?",
                "No. Confirm climate, soil, drainage and mature plant "
                "sizes with a local nursery before planting.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your garden and landscape?",
            "body": "Upload a photo of your garden and try a planting, patio and path idea.",
            "button": "Try Garden & Landscape Design now",
        },
        "studio_link": None,
    },
    "/features/tools/garden-planner": {
        # Garden Planner (section 5 companion). Owner images, 25 Dec 2026.
        # Single images only — no true pair, so slider None.
        "hero_title": "Plan your garden beds and paths before you plant",
        "hero_lead": (
            "Start from a photo of your garden and arrange the planting "
            "beds and paths inside the visible boundary — the fence, the "
            "door and the sunny spots stay as they are."
        ),
        "hero_image": "img/tools/user-gardenplan-flagstone-path.webp",
        "hero_alt": "Backyard vegetable and flower garden with three raised wooden beds, gravel paths, pink coneflowers, lavender and orange marigolds",
        "hero_section_image": "img/tools/user-gardenplan-flagstone-path.webp",
        "hero_section_alt": "Curved irregular flagstone garden path through a lawn and planted borders",
        "panel_title": "Plan your garden",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your garden",
            "hint": "JPG, PNG or WebP. Show the beds, the fence and the path.",
        },
        "groups": [
            {"id": "garden-type", "label": "Garden type",
             "options": ["Flower Garden", "Vegetable Garden", "Courtyard", "Water Garden", "Zen Garden", "Cottage Garden"],
             "default": "Flower Garden"},
            {"id": "beds", "label": "Beds",
             "options": ["Raised Beds", "Ground Beds", "Containers", "Mixed"],
             "default": "Raised Beds"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-gardenplan-raised-beds.webp",
                "Backyard vegetable and flower garden with three raised wooden beds, gravel paths, pink coneflowers, lavender and orange marigolds",
                "Raised beds with gravel paths",
            ),
        ],
        "prompt_template": (
            "Plan this {garden-type} with {beds}, keeping the visible "
            "boundary and the path to the door."
        ),
        "photo_preset": ("outdoor-design", "Garden planner"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What the garden planner covers",
            "eyebrow": "GARDEN PLANNER",
            "headline": "Plan your <span class=\"cap-red\">garden</span> beds and paths before you plant",
            "items": [
                (
                    "Beds that fit the boundary",
                    "Arrange beds inside the visible boundary, with room to "
                    "reach every plant without stepping on the soil.",
                ),
                (
                    "Paths between the beds",
                    "Link the door, the beds and the patio with paths that "
                    "stay clear of the main planting.",
                ),
                (
                    "Sun and water, noted first",
                    "Mark the sunny spots and the water point before the "
                    "beds are placed, so nothing is planted in the wrong place.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real garden-planner photo per row (Dec 2026,
            # alternating image+text rows). Row 1 the raised beds —
            # three wooden beds inside the dark fence boundary, gravel
            # paths between them to reach every plant. Row 2 the
            # woodland house — a stone-slab path through ferns and
            # hostas linking the house to the patio. Row 3 the
            # planters on a sunny stone patio — containers placed in
            # the sun, the sunny spot marked before the beds go in.
            # Row 1 is this page's example image and a Plants element
            # tile on the landscaping and garden-design pages; row 2
            # is an explore card here; row 3 is a Potted Plants
            # element tile on the landscaping and garden-design pages.
            # Aspects measured with PIL: all three 1.333, spread
            # 1.000 — the wide hedge-lawn (1.778) and sideyard-deck
            # (1.680) were swapped out so the three rows display at
            # matching heights. Full image, natural aspect. Bullets
            # drawn only from each row's own copy; no new words. No
            # captions (no figcaption in the competitor rows).
            "images": [
                ("img/tools/user-gardenplan-raised-beds.webp",
                 "Backyard vegetable and flower garden with three raised wooden beds, gravel paths, pink coneflowers, lavender and orange marigolds",
                 ""),
                ("img/tools/user-gardenplan-woodland-house.webp",
                 "Modern house in woodland with a stone-slab path through ferns and hostas to a patio",
                 ""),
                ("img/tools/user-gardenplan-planters-patio.webp",
                 "Terracotta and stone planters with boxwood and flowers on a stone patio by the steps",
                 ""),
            ],
            "bullets": [
                ["Arrange beds inside the visible boundary",
                 "With room to reach every plant",
                 "Without stepping on the soil"],
                ["Link the door, the beds and the patio",
                 "With paths",
                 "That stay clear of the main planting"],
                ["Mark the sunny spots and the water point",
                 "Before the beds are placed",
                 "So nothing is planted in the wrong place"],
            ],
            "icons": ["scan", "sparkle", "palette"],
        },
        "why": {
            "title": "Why plan the beds before planting",
            "items": [
                (
                    "Reach every plant",
                    "A bed wider than an arm's reach wastes its middle. "
                    "Plan the width before the soil goes in.",
                ),
                (
                    "Paths that stay dry",
                    "Gravel paths between beds keep feet dry and soil out "
                    "of the house. Place them on the plan first.",
                ),
                (
                    "Sun decides the crop",
                    "Vegetables, herbs and flowers each want different sun. "
                    "Note the sunny spots before choosing the beds.",
                ),
                (
                    "Compare two layouts on the same photo",
                    "Raised beds and ground beds look very different on "
                    "your own garden. Try both.",
                ),
                (
                    "A list you can shop from",
                    "The concept and your notes about sun, soil and water "
                    "make a clear list for the nursery.",
                ),
                (
                    "Part of the whole garden",
                    "When the beds work, open the garden designer and see "
                    "them with the patio and paths around them.",
                ),
            ],
        },
        "steps": {
            "title": "How to plan your garden online",
            "items": [
                (
                    "Photograph the garden",
                    "Show the beds, the fence, the path and the sunny areas "
                    "in one photo.",
                ),
                (
                    "Pick the garden type and the beds",
                    "Choose flower, vegetable or courtyard first, then "
                    "raised, ground or container beds.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo before buying soil or plants.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscape Design",
                    "Plan paths and planting for the whole front or back yard.",
                    "img/tools/user-landscape-boxy-after.webp",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-garden-cottage-bloom.webp",
                    "/features/tools/garden-design",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-gardenplan-woodland-house.webp",
                    "/use/ai-backyard-design",
                ),
            ],
        },
        "faq": [
            (
                "Is the garden planner free?",
                "Yes. Upload a garden photo and generate a planting concept "
                "without an account or a payment.",
            ),
            (
                "How is the planner different from garden design?",
                "The planner arranges the beds and paths. Garden design "
                "adds the patio, the planting style and the finished look.",
            ),
            (
                "Can I use my own garden photo?",
                "Yes — upload a photo of your garden showing the beds, the "
                "fence and the path.",
            ),
            (
                "What photo works best?",
                "One photo showing the beds, the fence, the path and the "
                "sunny areas, taken in daylight.",
            ),
            (
                "Can I plan a vegetable garden?",
                "Yes — pick Vegetable Garden and raised beds, and check sun "
                "and watering needs for each crop locally.",
            ),
            (
                "Does a concept replace local advice?",
                "No. Confirm climate, soil, drainage and mature plant "
                "sizes with a local nursery before planting.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your garden beds?",
            "body": "Upload a photo of your garden and try a bed and path layout.",
            "button": "Try Garden Planner now",
        },
        "studio_link": None,
    },
    "/features/tools/pool-design": {
        # Pool Design (exterior companion page). Owner images, 25 Dec 2026.
        # Single images only — no true pair, so slider None.
        "hero_title": "Place a pool beside your house before you dig",
        "hero_lead": (
            "Start from a photo of your backyard and place a pool with a "
            "terrace, shade and a clear route from the back door — the house "
            "facade and the garden layout stay as they are."
        ),
        "hero_image": "img/tools/user-pool-dusk.webp",
        "hero_alt": "Modern wood-and-white house at dusk with a rectangular pool, palms and tropical planting",
        "hero_section_image": "img/tools/user-pool-front.webp",
        "hero_section_alt": "Modern white-and-wood house with a flat roof, full glass walls and a rectangular pool in the foreground",
        "panel_title": "Plan your pool",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your backyard",
            "hint": "JPG, PNG or WebP. Show the house, the sunny hours and the route from the back door.",
        },
        "groups": [
            {"id": "pool-shape", "label": "Pool shape",
             "options": ["Rectangular", "Freeform", "Lap Pool", "Plunge Pool"],
             "default": "Rectangular"},
            {"id": "surroundings", "label": "Surroundings",
             "options": ["Stone Terrace", "Wood Deck", "Lawn", "Pergola"],
             "default": "Stone Terrace"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-pool-dusk.webp",
                "Modern wood-and-white house at dusk with a rectangular pool, palms and tropical planting",
                "Rectangular pool at dusk",
            ),
        ],
        "prompt_template": (
            "Design this pool as a {pool-shape} pool with a {surroundings}, "
            "keeping the house facade and the garden layout."
        ),
        "photo_preset": ("outdoor-design", "Pool design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What pool design on this page covers",
            "eyebrow": "POOL DESIGN",
            "headline": "Place a <span class=\"cap-red\">pool</span> beside your house before you dig",
            "items": [
                (
                    "Pool shape against the house",
                    "A rectangular pool parallel to the house and a freeform "
                    "pool across the garden sit very differently. Compare "
                    "them on the same photo.",
                ),
                (
                    "Terrace, shade and a dry route",
                    "Place the terrace and the shade, and keep a separate "
                    "dry route from the back door to the seating area.",
                ),
                (
                    "Safety and drainage, visible first",
                    "A pool needs a barrier, drainage and a services check. "
                    "The concept keeps those questions in view from the start.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real pool photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the rectangular pool parallel
            # to the house — stone terrace, loungers and a vine-covered
            # pergola at dusk. Row 2 the terrace under the pergola —
            # dining table, fire pit and grill, steps from the back
            # doors to the seating, no pool in frame. Row 3 is
            # imageless: the only remaining pool-set image is a pond
            # with a waterfall (user-pool-pond-garden.webp), not a
            # pool, and no image shows a barrier or drainage. Both
            # row images are explore cards on this page (row 1 ->
            # Backyard Design, row 2 -> Patio Design). Aspects
            # measured with PIL: both 1.333, spread 1.000. Full
            # image, natural aspect. Bullets drawn only from each
            # row's own copy; no new words. No captions (no figcaption
            # in the competitor rows).
            "images": [
                ("img/tools/user-pool-pergola-dusk.webp",
                 "Rectangular pool parallel to the house with a stone terrace, loungers and a vine-covered pergola at dusk",
                 ""),
                ("img/tools/user-pool-pergola-elevated.webp",
                 "Stone terrace with a vine-covered pergola, dining table, fire pit and grill at dusk",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["A rectangular pool parallel to the house and a freeform pool across the garden",
                 "Sit very differently",
                 "Compare them on the same photo"],
                ["Place the terrace and the shade",
                 "Keep a separate dry route",
                 "From the back door to the seating area"],
                ["A pool needs a barrier, drainage and a services check",
                 "The concept keeps those questions in view",
                 "From the start"],
            ],
            "icons": ["palette", "sparkle", "scan"],
        },
        "why": {
            "title": "Why place the pool on screen first",
            "items": [
                (
                    "A pool is hard to move",
                    "Once it is dug, the pool stays. See its shape and "
                    "position on your own backyard first.",
                ),
                (
                    "Sun decides the terrace",
                    "Mark the sunny hours before the terrace is placed, so "
                    "the loungers get sun and the shade falls where people sit.",
                ),
                (
                    "Keep a dry route",
                    "The route from the back door to the seating area should "
                    "stay dry. Plan it before the pool goes in.",
                ),
                (
                    "Compare two shapes on the same photo",
                    "Rectangular and freeform pools suit different gardens. "
                    "Try both on your own backyard.",
                ),
                (
                    "A brief a professional can review",
                    "The original photo, the concept and your notes about "
                    "sun, drainage and access are what a professional needs.",
                ),
                (
                    "Part of the whole backyard",
                    "When the pool works, open the backyard designer and see "
                    "it with the seating, deck and planting around it.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your pool online",
            "items": [
                (
                    "Photograph the backyard",
                    "Show the house, the sunny hours and the route from the "
                    "back door in one photo.",
                ),
                (
                    "Pick the shape and the surroundings",
                    "Choose the pool shape, then the terrace, deck or lawn "
                    "around it.",
                ),
                (
                    "Generate and prepare a review",
                    "Generate the concept, check it against the original "
                    "photo, then have a professional review safety, drainage "
                    "and structure before excavation.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-pool-pergola-dusk.webp",
                    "/use/ai-backyard-design",
                ),
                (
                    "Patio Design",
                    "A paved patio with seating, shade and a fire pit.",
                    "img/tools/user-pool-pergola-elevated.webp",
                    "/features/tools/patio-design",
                ),
                (
                    "Landscape Design",
                    "Plan paths and planting for the front or back yard.",
                    "img/tools/user-landscape-boxy-after.webp",
                    "/features/landscaping",
                ),
            ],
        },
        "faq": [
            (
                "Is pool design free?",
                "Yes. Upload a backyard photo and generate a pool concept "
                "without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The house, the sunny hours and the route from the back "
                "door, in one daylight photo.",
            ),
            (
                "Can I use my own backyard photo?",
                "Yes — upload a photo of your backyard showing the house "
                "and the area for the pool.",
            ),
            (
                "Does a concept confirm the pool can be built?",
                "No. Use the preview to discuss appearance and position. "
                "A qualified professional must check safety, drainage, "
                "structure and local rules.",
            ),
            (
                "What about fencing and safety?",
                "Pools need a barrier and local safety rules apply. Confirm "
                "them with a professional before excavation.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to place a pool in your backyard?",
            "body": "Upload a photo of your backyard and try a pool shape and terrace.",
            "button": "Try Pool Design now",
        },
        "studio_link": None,
    },
    "/features/tools/driveway-design": {
        # Driveway Design (exterior companion page). Owner images,
        # 25 Dec 2026. Single images only — no true pair, so slider None.
        "hero_title": "Plan a driveway that fits the house and the street",
        "hero_lead": (
            "Start from a photo of your house front and plan a driveway in "
            "a material and layout that fit the entrance — the facade, the "
            "gate and the walking route to the door stay as they are."
        ),
        "hero_image": "img/tools/user-driveway-gravel-picket.webp",
        "hero_alt": "Grey shingle house with a gravel circular driveway and a white picket fence and gate",
        "hero_section_image": "img/tools/user-driveway-craftsman.webp",
        "hero_section_alt": "Two-storey Craftsman house with a garage, beige siding, brown trim and a concrete driveway",
        "panel_title": "Plan your driveway",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your house front",
            "hint": "JPG, PNG or WebP. Show the entrance, the gate and the street.",
        },
        "groups": [
            {"id": "material", "label": "Driveway material",
             "options": ["Gravel", "Concrete", "Stone Pavers", "Asphalt", "Brick"],
             "default": "Stone Pavers"},
            {"id": "layout", "label": "Driveway layout",
             "options": ["Straight", "Circular", "Curved"],
             "default": "Straight"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-driveway-gravel-picket.webp",
                "Grey shingle house with a gravel circular driveway and a white picket fence and gate",
                "Gravel circular driveway",
            ),
        ],
        "prompt_template": (
            "Redesign this driveway in {material} with a {layout} layout, "
            "keeping the house facade, the entrance and the route to the garage."
        ),
        "photo_preset": ("outdoor-design", "Driveway design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What driveway design on this page covers",
            "eyebrow": "DRIVEWAY DESIGN",
            "headline": "Plan a <span class=\"cap-red\">driveway</span> that fits the house",
            "items": [
                (
                    "Material against the house",
                    "Gravel, concrete, stone pavers, asphalt and brick each "
                    "sit differently against the facade. Compare them on the "
                    "same front.",
                ),
                (
                    "Turning space, drawn in",
                    "Measure the vehicle length and the turning area, then "
                    "draw the driveway with the car parked and the doors open.",
                ),
                (
                    "A walking route that stays clear",
                    "Keep a separate walking route to the entrance that does "
                    "not cross the turning space.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # No row images (Dec 2026): the only two images that show
            # a driveway are the hero (user-driveway-gravel-picket.
            # webp, a gravel circular driveway) and the hero-section
            # image (user-driveway-craftsman.webp, a concrete driveway
            # and garage), and neither may be used as a row image.
            # The remaining set shows no driveway at all — cottage-
            # slate and taupe-tower are house fronts, and iron-gate
            # is a garden gate with a stone path. Iron-gate does fit
            # row 3 (a walking route to the entrance), but the
            # template pairs images to rows in order, so listing it
            # would show it next to row 1 (driveway materials) — a
            # mismatch — so all three rows use the shared
            # placeholder (below) instead. Bullets drawn only from each
            # row's own copy; no new words.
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
            "bullets": [
                ["Gravel, concrete, stone pavers, asphalt and brick",
                 "Each sit differently against the facade",
                 "Compare them on the same front"],
                ["Measure the vehicle length and the turning area",
                 "Draw the driveway with the car parked",
                 "And the doors open"],
                ["Keep a separate walking route to the entrance",
                 "That does not cross",
                 "The turning space"],
            ],
            "icons": ["palette", "scan", "sparkle"],
        },
        "why": {
            "title": "Why plan the driveway before laying a surface",
            "items": [
                (
                    "The driveway meets the street",
                    "It is the first thing visitors see and the last thing "
                    "you drive over. Its material sets the tone for the house.",
                ),
                (
                    "Turning space is easy to forget",
                    "A driveway that fits the car but not the turn is a daily "
                    "annoyance. Draw the turn on the plan first.",
                ),
                (
                    "Drainage falls one way",
                    "Check the street crossover and the drainage fall before "
                    "choosing a surface — water has to go somewhere.",
                ),
                (
                    "Gate swing and sightlines",
                    "Confirm the gate swing and the sightlines at the "
                    "entrance before laying a surface.",
                ),
                (
                    "Compare two materials on the same front",
                    "Stone pavers and gravel look very different on your own "
                    "house front. Try both.",
                ),
                (
                    "A brief a contractor can price",
                    "The original photo, the concept and your notes about "
                    "the crossover and drainage make the scope clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your driveway online",
            "items": [
                (
                    "Photograph the front",
                    "Show the entrance, the gate, the garage and the street "
                    "in one photo.",
                ),
                (
                    "Pick a material and a layout",
                    "Choose the surface and whether the driveway runs "
                    "straight, circular or curved.",
                ),
                (
                    "Generate and prepare a review",
                    "Generate the concept, check the turning space and the "
                    "walking route, then confirm the crossover and drainage "
                    "locally.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-driveway-taupe-tower.webp",
                    "/features/exterior-design",
                ),
                (
                    "AI Roof Design",
                    "Try a new roof style, shape, colour and material.",
                    "img/tools/user-driveway-cottage-slate.webp",
                    "/features/tools/roof-design",
                ),
                (
                    "Fence Design",
                    "Plan a fence for the plot boundary and the gate.",
                    "img/tools/user-driveway-iron-gate.webp",
                    "/features/tools/fence-design",
                ),
            ],
        },
        "faq": [
            (
                "Is driveway design free?",
                "Yes. Upload a house-front photo and generate a driveway "
                "concept without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The entrance, the gate, the garage and the street, in one "
                "daylight photo.",
            ),
            (
                "Can I use my own house photo?",
                "Yes — upload a photo of your house front showing the "
                "entrance and the area for the driveway.",
            ),
            (
                "What measurements should I record first?",
                "The vehicle length, the turning area, the gate swing and "
                "the drainage fall.",
            ),
            (
                "Does a concept replace a local check?",
                "No. Check the street crossover, drainage and surface "
                "material against local rules before laying a surface.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your driveway?",
            "body": "Upload a photo of your house front and try a driveway material and layout.",
            "button": "Try Driveway Design now",
        },
        "studio_link": None,
    },
    "/features/tools/fence-design": {
        # Fence Design (exterior companion page). Owner images, 25 Dec 2026.
        # Single images only — no true pair, so slider None.
        "hero_title": "Plan a fence that fits the house and the street",
        "hero_lead": (
            "Start from a photo of your plot boundary and plan a fence in a "
            "material and style that fit the house — the garden, the "
            "entrance path and the gate stay as they are."
        ),
        "hero_image": "img/tools/user-fence-wood-plank.webp",
        "hero_alt": "Plain vertical-plank timber fence with a grass strip below and blue sky",
        "hero_section_image": "img/tools/user-fence-splitrail.webp",
        "hero_section_alt": "White farmhouse with a dark metal roof, wildflower meadow garden, stone-slab path and split-rail fence",
        "panel_title": "Plan your fence",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your plot boundary",
            "hint": "JPG, PNG or WebP. Show the boundary, the gate and the house.",
        },
        "groups": [
            {"id": "material", "label": "Fence material",
             "options": ["Timber", "Metal", "Brick", "Composite", "Mixed"],
             "default": "Timber"},
            {"id": "style", "label": "Fence style",
             "options": ["Picket", "Panel", "Slatted", "Post and Rail"],
             "default": "Panel"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-fence-wood-plank.webp",
                "Plain vertical-plank timber fence with a grass strip below and blue sky",
                "Timber plank fence",
            ),
        ],
        "prompt_template": (
            "Design this fence in {material} with a {style} style, keeping "
            "the garden, the entrance path and the gate."
        ),
        "photo_preset": ("outdoor-design", "Fence design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What fence design on this page covers",
            "eyebrow": "FENCE DESIGN",
            "headline": "Plan a <span class=\"cap-red\">fence</span> that fits the house",
            "items": [
                (
                    "Material against the house",
                    "Timber, metal, brick and composite each sit differently "
                    "against the facade. Compare them on the same boundary.",
                ),
                (
                    "Height, gate and sightlines",
                    "Compare a low front fence that keeps the house visible "
                    "with a taller side fence for privacy.",
                ),
                (
                    "The boundary, checked first",
                    "Measure the boundary and mark the gate, the driveway "
                    "and any existing trees before choosing a style.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real fence photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the red-brick Georgian house —
            # a low brick wall and boxwood hedge against a brick
            # facade, the material story. Row 2 the modern grey house
            # — an open front with black metal railings and wood
            # cladding, the house fully visible from the street.
            # Row 3 is imageless: the boundary image is the hedge
            # corridor (user-fence-hedge-corridor.webp, a tall hedge
            # wall with a wood gate), and it is 1.778 wide against
            # the section's 1.333 pair, so it would dominate the
            # section. Both row images are explore cards on this page
            # (row 1 -> Exterior Design, row 2 -> Driveway Design).
            # Aspects measured with PIL: both 1.333, spread 1.000.
            # Full image, natural aspect. Bullets drawn only from
            # each row's own copy; no new words. No captions (no
            # figcaption in the competitor rows).
            "images": [
                ("img/tools/user-fence-georgian.webp",
                 "Red-brick Georgian house with a low brick wall and boxwood hedge at the front",
                 ""),
                ("img/tools/user-fence-grey-front.webp",
                 "Modern grey house with wood cladding, black metal railings and a concrete drive",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["Timber, metal, brick and composite",
                 "Each sit differently against the facade",
                 "Compare them on the same boundary"],
                ["Compare a low front fence",
                 "That keeps the house visible",
                 "With a taller side fence for privacy"],
                ["Measure the boundary",
                 "Mark the gate, the driveway and any existing trees",
                 "Before choosing a style"],
            ],
            "icons": ["palette", "scan", "sparkle"],
        },
        "why": {
            "title": "Why plan the fence before ordering materials",
            "items": [
                (
                    "The fence frames the house",
                    "From the street, the fence is the frame around the "
                    "house. Its height and material set the first impression.",
                ),
                (
                    "Front and side want different fences",
                    "A low picket front and a tall private side are often "
                    "the right pair. Compare both on the same photo.",
                ),
                (
                    "Gate position decides the route",
                    "Mark the gate, the driveway and the path before the "
                    "fence goes up — moving a gate later is expensive.",
                ),
                (
                    "Height rules are local",
                    "Fence height, materials and placement can be restricted "
                    "by local rules and neighbours. Check before ordering.",
                ),
                (
                    "Compare two styles on the same boundary",
                    "A slatted fence and a picket fence look very different "
                    "on your own plot. Try both.",
                ),
                (
                    "A brief a contractor can price",
                    "The original photo, the concept and your notes about "
                    "the boundary and the gate make the scope clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your fence online",
            "items": [
                (
                    "Photograph the boundary",
                    "Show the boundary, the gate, the driveway and the house "
                    "in one photo.",
                ),
                (
                    "Pick a material and a style",
                    "Choose the fence material and whether the front stays "
                    "low and open or tall and private.",
                ),
                (
                    "Generate and prepare a review",
                    "Generate the concept, check the gate and sightlines, "
                    "then confirm the boundary line and local rules.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-fence-georgian.webp",
                    "/features/exterior-design",
                ),
                (
                    "Landscape Design",
                    "Plan paths and planting for the front or back yard.",
                    "img/tools/user-landscape-boxy-after.webp",
                    "/features/landscaping",
                ),
                (
                    "Driveway Design",
                    "Plan a driveway that fits the house and the street.",
                    "img/tools/user-fence-grey-front.webp",
                    "/features/tools/driveway-design",
                ),
            ],
        },
        "faq": [
            (
                "Is fence design free?",
                "Yes. Upload a boundary photo and generate a fence concept "
                "without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The boundary, the gate, the driveway and the house, in one "
                "daylight photo.",
            ),
            (
                "Can I use my own plot photo?",
                "Yes — upload a photo of your plot boundary showing the "
                "gate and the house.",
            ),
            (
                "What measurements should I record first?",
                "The boundary line, the gate position, the driveway and any "
                "existing trees.",
            ),
            (
                "Does a concept replace a local check?",
                "No. Fence height, materials and placement can be restricted "
                "by local rules and neighbours. Confirm the boundary line "
                "and any planning requirements before ordering materials.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your fence?",
            "body": "Upload a photo of your plot boundary and try a fence material and style.",
            "button": "Try Fence Design now",
        },
        "studio_link": None,
    },
    "/features/tools/door-and-window-design": {
        # Door and Window Design (exterior companion page). Owner images,
        # 25 Dec 2026. The hero is an annotated diagram (labels baked in:
        # Colonial Style, Gable Roof, Brick Veneer, Double-Hung Windows)
        # — used as an explainer image, not a clean photo. No true pair,
        # so slider None.
        "hero_title": "Compare doors and windows on your own facade",
        "hero_lead": (
            "Start from a photo of your house front and compare a new front "
            "door with matching window trim — the facade, the roofline and "
            "the openings stay as they are. The diagram below labels the "
            "parts of a Colonial facade: style, roof, veneer and windows."
        ),
        "hero_image": "img/tools/user-doorwindow-colonial-diagram.webp",
        "hero_alt": "Two-storey Colonial house front with teal annotation labels: Colonial Style, Gable Roof, Brick Veneer, Double-Hung Windows",
        "hero_section_image": "img/tools/user-doorwindow-zen-house.webp",
        "hero_section_alt": "Japanese-style wooden house with a zen garden, stone lantern, stepping stones and a red maple",
        "panel_title": "Design your doors and windows",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your house front",
            "hint": "JPG, PNG or WebP. Show the front door and the windows.",
        },
        "groups": [
            {"id": "door", "label": "Front door",
             "options": ["Timber", "Glass", "Steel", "Composite"],
             "default": "Timber"},
            {"id": "window", "label": "Windows",
             "options": ["Double-Hung", "Casement", "Sliding", "Picture"],
             "default": "Double-Hung"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-doorwindow-colonial-diagram.webp",
                "Two-storey Colonial house front with teal annotation labels: Colonial Style, Gable Roof, Brick Veneer, Double-Hung Windows",
                "Colonial facade diagram",
            ),
        ],
        "prompt_template": (
            "Compare a {door} front door with {window} windows in the "
            "existing openings, keeping the facade and the roofline."
        ),
        "photo_preset": ("interiors", "Door and window design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What door and window design on this page covers",
            "eyebrow": "DOOR AND WINDOW DESIGN",
            "headline": "Compare <span class=\"cap-red\">doors</span> and windows on your own facade",
            "items": [
                (
                    "Door and windows together",
                    "Compare a timber-framed door with matching window trim "
                    "in the existing openings, so the front reads as one design.",
                ),
                (
                    "The parts, labelled",
                    "The diagram below names the parts of a facade — style, "
                    "roof, veneer and windows — so the choices are clear.",
                ),
                (
                    "Openings stay put",
                    "The concept keeps the openings where they are. Only "
                    "the door and the trim change.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real door-and-window photo per row (Dec 2026,
            # alternating image+text rows). Row 1 the thatched
            # cottage — timber-framed door and matching leaded
            # windows under a rose-covered porch, the front reading
            # as one design. Row 2 is imageless: its subject is the
            # facade diagram, which is this page's hero image and may
            # not be used as a row image. Row 3 the modern luxury
            # white house — floor-to-ceiling glass walls, the openings
            # themselves are the facade. NOTE: the template pairs
            # images to rows in order (images[i] sits next to row
            # i+1) and cannot skip a middle row, so the luxury-white
            # house sits next to row 2 and row 3 renders imageless
            # (cap-row-single) — see report. Row 1 is a style tile
            # on the landscaping page; row 2's image is an explore
            # card on this page. Aspects measured with PIL: both
            # 1.000 (square), spread 1.000 — the wide cottage-cedar
            # (1.764) was swapped out so the rows display at matching
            # heights. Full image, natural aspect. Bullets drawn only
            # from each row's own copy; no new words. No captions (no
            # figcaption in the competitor rows).
            "images": [
                ("img/tools/user-doorwindow-thatched.webp",
                 "Thatched cottage with a dense cottage flower garden, purple foxgloves and a picket fence",
                 ""),
                ("img/tools/user-doorwindow-luxury-white.webp",
                 "Modern luxury white house with floor-to-ceiling glass walls and glass balconies",
                 ""),
                ("img/tools/placeholder-photo-coming-soon.webp",
                 "Photo coming soon — temporary placeholder",
                 ""),
            ],
            "bullets": [
                ["Compare a timber-framed door with matching window trim",
                 "In the existing openings",
                 "So the front reads as one design"],
                ["The diagram below names the parts of a facade",
                 "Style, roof, veneer and windows",
                 "So the choices are clear"],
                ["The concept keeps the openings where they are",
                 "Only the door",
                 "And the trim change"],
            ],
            "icons": ["palette", "scan", "sparkle"],
        },
        "why": {
            "title": "Why compare doors and windows together",
            "items": [
                (
                    "The door sets the first impression",
                    "Visitors meet the front door before anything else. Its "
                    "material and colour set the tone for the house.",
                ),
                (
                    "Trim ties the front together",
                    "Matching window trim makes the door look intentional "
                    "instead of added on.",
                ),
                (
                    "Openings decide the light",
                    "Double-hung, casement, sliding and picture windows each "
                    "let in different light. Compare them on your facade.",
                ),
                (
                    "Keep the facade honest",
                    "The roofline and the wall stay. Only the door and the "
                    "trim change, so the result is still your house.",
                ),
                (
                    "Compare before you commit",
                    "Generate two door and window directions on the same "
                    "photo and keep the one that fits.",
                ),
                (
                    "A brief a joiner can price",
                    "The original photo, the concept and your notes about "
                    "the openings make the scope clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your doors and windows online",
            "items": [
                (
                    "Upload your house-front photo",
                    "Show the front door and the windows in one daylight photo.",
                ),
                (
                    "Pick a door and a window type",
                    "Choose the door material and the window type — or "
                    "describe a custom change in your own words.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo, including the roofline.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-doorwindow-luxury-white.webp",
                    "/features/exterior-design",
                ),
                (
                    "AI Roof Design",
                    "Try a new roof style, shape, colour and material.",
                    "img/tools/user-doorwindow-cottage-cedar.webp",
                    "/features/tools/roof-design",
                ),
                (
                    "Exterior Paint Visualizer",
                    "Repaint the facade and compare colours on the same house.",
                    "img/tools/user-paint-craftsman-green.webp",
                    "/features/tools/exterior-paint",
                ),
            ],
        },
        "faq": [
            (
                "Is door and window design free?",
                "Yes. Upload a house-front photo and generate a concept "
                "without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The front door and the windows, in one daylight photo.",
            ),
            (
                "Can I use my own house photo?",
                "Yes — upload a photo of your house front showing the door "
                "and the windows.",
            ),
            (
                "Will it keep my openings where they are?",
                "The prompt asks for the existing openings to be kept. "
                "Always check the result against the original photo.",
            ),
            (
                "What does the diagram below show?",
                "A Colonial house front with its parts labelled: Colonial "
                "Style, Gable Roof, Brick Veneer and Double-Hung Windows.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to compare doors and windows?",
            "body": "Upload a photo of your house front and try a door material and window type.",
            "button": "Try Door and Window Design now",
        },
        "studio_link": None,
    },
    "/features/tools/exterior-paint": {
        # Exterior Paint Visualizer (section 3 of 8). Owner images,
        # 25 Dec 2026. TWO true pairs, verified by direct viewing: the
        # main slider (green Craftsman -> same house blue-grey) and the
        # second slider (terracotta Craftsman -> same house beige). The
        # nine Craftsman colour images are FOUR different houses, not one
        # (House A: green/blue-grey/terracotta/beige; House B: pink/light
        # blue; House C: sage/white trim; House D: two beiges) — only
        # House A supplies same-house Palette tiles. The Palette has 3
        # photo tiles (Sage & Cream, High Contrast GAP, Warm Neutral);
        # the finish grid has 6 slots (Keep Current BLANK by design + 5
        # material close-ups). Composites are shown whole, never split.
        "hero_title": "Preview Exterior Colors on Your Own Home",
        "hero_lead": (
            "Upload a photo of your house, pick the surfaces to paint and a colour, and preview the new facade side by side with the original."
        ),
        "hero_image": "img/tools/user-paint-craftsman-bluegrey.webp",
        "hero_alt": "The same Craftsman house with slate blue-grey siding, cream trim and a cream garage door",
        "hero_section_image": "img/tools/user-paint-craftsman-split.webp",
        "hero_section_alt": "The same Craftsman house split down the middle — white siding with black trim on the left, sage-green siding with cream trim on the right",
        "panel_title": "Visualize your exterior paint",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your house",
            "hint": "JPG, PNG or WebP. A straight-on daytime photo works best.",
        },
        "groups": [
            {"id": "area", "label": "Select Area", "multi": True,
             "options": ["Siding", "Trim", "Front Door", "Garage Door", "Shutters", "Brick", "Stone"],
             "default": ["Siding", "Trim", "Front Door"]},
            {
                "id": "color-style",
                "label": "Color Palette",
                "options": [
                    "Sage & Cream",
                    "Warm Neutral"
                ],
                "default": "Sage & Cream",
                "modal": {
                    "id": "paint-colour-modal",
                    "title": "Color Palette",
                    "tiles": [
                        {
                            "label": "Sage & Cream",
                            "image": "img/tools/user-paint-craftsman-green.webp",
                            "alt": "The same Craftsman house with green siding, sage trim, a brown wood door and a sage/tan garage"
                        },
                        {
                            "label": "Warm Neutral",
                            "image": "img/tools/user-paint-craftsman-beige.webp",
                            "alt": "The same Craftsman house with beige/cream siding, brown trim, a brown door and a brown garage"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {
                "id": "finish",
                "label": "Material Finish",
                "options": [
                    "Keep Current",
                    "Painted Siding",
                    "Painted Brick",
                    "Stucco",
                    "Wood Tone",
                    "Stone Look"
                ],
                "default": "Keep Current",
                "modal": {
                    "id": "paint-finish-modal",
                    "title": "Material Finish",
                    "tiles": [
                        {
                            "label": "Keep Current",
                            "image": None,
                            "alt": "Keep the current finish — no change"
                        },
                        {
                            "label": "Painted Siding",
                            "image": "img/tools/user-paint-swatch-sage-siding.webp",
                            "alt": "Sage-green painted horizontal wood siding"
                        },
                        {
                            "label": "Painted Brick",
                            "image": "img/tools/user-paint-swatch-white-brick.webp",
                            "alt": "White painted brick"
                        },
                        {
                            "label": "Stucco",
                            "image": "img/tools/user-paint-swatch-beige-stucco.webp",
                            "alt": "Beige stucco texture"
                        },
                        {
                            "label": "Wood Tone",
                            "image": "img/tools/user-paint-swatch-redwood.webp",
                            "alt": "Warm redwood siding"
                        },
                        {
                            "label": "Stone Look",
                            "image": "img/tools/user-paint-swatch-stacked-stone.webp",
                            "alt": "Stacked stone veneer"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-paint-craftsman-green.webp",
                "The same Craftsman house with green siding, sage trim and a sage garage door with tan panels",
                "Green Craftsman house",
            ),
            (
                "img/tools/user-paint-craftsman-bluegrey.webp",
                "The same Craftsman house with slate blue-grey siding, cream trim and a cream garage door",
                "Blue-grey Craftsman house",
            ),
            (
                "img/tools/user-paint-craftsman-terracotta.webp",
                "The same Craftsman house with terracotta siding, olive-green trim and an olive garage door",
                "Terracotta Craftsman house",
            ),
            (
                "img/tools/user-paint-craftsman-beige.webp",
                "The same Craftsman house with beige siding, brown trim and a solid brown garage door",
                "Beige Craftsman house",
            ),
        ],
        "prompt_template": (
            "Repaint the {area} of this house exterior in {color-style} "
            "({finish}), keeping the roof, windows, doors and brick "
            "or stone details."
        ),
        "photo_preset": ("outdoor-design", "Exterior paint"),
        "slider": {
            # Owner-supplied TRUE pair (25 Dec 2026), verified by direct
            # viewing: the SAME Craftsman house from the same front
            # viewpoint — green siding and a sage garage door, then slate
            # blue-grey siding and a cream garage door. Only the colours
            # change; the porch, door, shrubs, trees and neighbours are
            # identical.
            "before": "img/tools/user-paint-craftsman-green.webp",
            "after": "img/tools/user-paint-craftsman-bluegrey.webp",
            "before_alt": "The same Craftsman house with green siding, sage trim and a sage garage door with tan panels",
            "after_alt": "The same Craftsman house with slate blue-grey siding, cream trim and a cream garage door",
            "wood_tint": False,
        },
        # Second TRUE pair (25 Dec 2026), verified by direct viewing:
        # the SAME Craftsman house — terracotta siding with olive trim,
        # then beige siding with brown trim. Only the colours change.
        "extra_sliders": [
            {
                "title": "The same house in terracotta, then beige",
                "lead": "The same Craftsman house from the same viewpoint: terracotta siding with olive-green trim, then beige siding with brown trim.",
                "before": "img/tools/user-paint-craftsman-terracotta.webp",
                "after": "img/tools/user-paint-craftsman-beige.webp",
                "before_alt": "The same Craftsman house with terracotta siding, olive-green trim and an olive garage door",
                "after_alt": "The same Craftsman house with beige siding, brown trim and a solid brown garage door",
                "caption": "Before: terracotta. After: beige — the same house, only the paint changed.",
            },
        ],
        "result_pill": "AI-Generated Result",
        "media": None,
        "capabilities": {
            "title": "What the exterior paint visualizer does",
            "eyebrow": "EXTERIOR PAINT VISUALIZER",
            "headline": "Preview Exterior <span class=\"cap-red\">Colors</span> on Your Own Home",
            "items": [
                (
                    "Preview paint on your own facade",
                    "Upload a photo and see the colour on your walls, not "
                    "on a swatch card — the house, the light and the garden "
                    "stay as they are.",
                ),
                (
                    "Compare colours on the same house",
                    "Try green, blue-grey, terracotta or beige on the same "
                    "photo and compare them side by side before buying paint.",
                ),
                (
                    "Pick the surface, not just the colour",
                    "Paint the siding, the trim, the front door, the garage "
                    "door or the shutters — the tool only changes the "
                    "surfaces you name.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real paint photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the beige Craftsman house in
            # daylight — the colour on the walls, house, light and
            # garden all as they are. Row 2 the four colourways — the
            # same house in tan, grey, white and wood-green, the
            # side-by-side comparison (kept from the old legacy
            # image). Row 3 the sage-green Craftsman — white trim,
            # brown door, white garage, every surface named in the
            # row visible (kept from the old legacy image_after).
            # Row 1 is a styles-grid tile on this page; row 3 is
            # also a styles-grid tile. Aspects measured with PIL: all
            # three 1.333, spread 1.000 — the wide colourways
            # (pink/lightblue 1.778) were swapped out so the three
            # rows display at matching heights. Full image, natural
            # aspect. Bullets drawn only from each row's own copy; no
            # new words. No captions (no figcaption in the competitor
            # rows).
            "images": [
                ("img/tools/user-paint-craftsman-beige-day.webp",
                 "Beige Craftsman house with white trim, a black front door and a white double garage",
                 ""),
                ("img/tools/user-paint-four-colourways.webp",
                 "The same two-storey house with a garage in four colour schemes — tan and brown, grey and black, white and black, wood siding with a green metal roof",
                 ""),
                ("img/tools/user-paint-craftsman-sage.webp",
                 "Sage-green Craftsman house with white trim, a brown door and a white garage — the exact Sage & Cream colourway",
                 ""),
            ],
            "bullets": [
                ["Upload a photo",
                 "See the colour on your walls, not on a swatch card",
                 "The house, the light and the garden stay as they are"],
                ["Try green, blue-grey, terracotta or beige",
                 "On the same photo",
                 "Compare them side by side before buying paint"],
                ["Paint the siding, the trim, the front door, the garage door or the shutters",
                 "The tool only changes",
                 "The surfaces you name"],
            ],
            "icons": ["scan", "palette", "sparkle"],
        },
        "why": {
            "title": "Why preview exterior paint here",
            "items": [
                (
                    "A colour looks different on a whole wall",
                    "A swatch is a few centimetres; a facade is a whole "
                    "house. Preview the colour at full size first.",
                ),
                (
                    "Your light, not a showroom",
                    "A colour looks different in your street's light than on "
                    "a card. Preview it where it will actually live.",
                ),
                (
                    "One house, four colours",
                    "The Craftsman house below shows four colour directions "
                    "on the same walls — drag the sliders to compare them.",
                ),
                (
                    "Keep the roof and the brick",
                    "The roof, the windows and the stone porch columns stay. "
                    "Only the painted surfaces change.",
                ),
                (
                    "Check before you buy",
                    "Exterior paint is a big job. Seeing the colour on your "
                    "own facade first beats repainting it later.",
                ),
                (
                    "Part of the whole house",
                    "When the colour works, open the same brief in the home "
                    "exterior designer and see it with a new style and porch.",
                ),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                (
                    "Upload your house photo",
                    "Take it straight-on, in daylight, with the facade you "
                    "want to paint fully in frame. Or choose an example image.",
                ),
                (
                    "Pick a colour style and a finish",
                    "Choose a colour story, the surfaces to paint and the "
                    "finish — the panel keeps the roof, windows and doors.",
                ),
                (
                    "Generate and compare",
                    "Press Generate to see the concept for your photo, then "
                    "compare it with the original before you buy the paint.",
                ),
            ],
        },
        # Colour-example gallery: five single house photos in different
        # colours (25 Dec 2026, owner images) — never pairs.
        "styles": {
            "title": "More colour ideas to try",
            "tiles": [
                ("img/tools/user-paint-craftsman-pink.webp", "Pink and lavender",
                 "Pink and lavender Craftsman house with a garage, wood front door and stone porch columns"),
                ("img/tools/user-paint-craftsman-lightblue.webp", "Light blue",
                 "Light-blue Craftsman house with white trim, a wood front door and stone porch columns"),
                ("img/tools/user-paint-craftsman-sage.webp", "Sage green",
                 "Sage-green Craftsman house with a porch, white garage and white hydrangeas"),
                ("img/tools/user-paint-craftsman-beige-day.webp", "Beige",
                 "Beige and grey Craftsman house with a black front door, white double garage and a covered porch"),
                ("img/tools/user-paint-craftsman-beige-sunny.webp", "Warm beige",
                 "Beige Craftsman house in sun with a double front gable, white porch columns and hydrangeas"),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-exterior-style-split.webp",
                    "/features/exterior-design",
                ),
                (
                    "AI Roof Design",
                    "Try a new roof style, shape, colour and material.",
                    "img/tools/user-paint-farmhouse-metalroof.webp",
                    "/features/tools/roof-design",
                ),
                (
                    "Deck Design",
                    "Plan a deck with a board material and a railing style.",
                    "img/tools/user-paint-deck-whitebrick.webp",
                    "/features/tools/deck-design",
                ),
            ],
        },
        "faq": [
            (
                "Is the exterior paint visualizer free?",
                "Yes. The panel on this page is free to try on the example "
                "photos, and there is no login.",
            ),
            (
                "Which surfaces can I repaint?",
                "Siding, trim, the front door, the garage door, shutters, "
                "brick or stone — pick the surface in the panel, or upload "
                "any house photo.",
            ),
            (
                "Does it change my roof too?",
                "No. Only the surfaces you select change colour. The roof, "
                "windows and doors stay as they are.",
            ),
            (
                "How accurate is the colour?",
                "It is a preview, not a paint match. The concept shows the "
                "direction of the colour in your light, but always check a "
                "real paint sample against the wall before buying.",
            ),
            (
                "Can I paint just the front door?",
                "Yes. Choose Front Door in Select Area to change only the door.",
            ),
            (
                "Do I need to sign up?",
                "No. There is no account on this site, and your photo is "
                "only used to make your design.",
            ),
            (
                "What happens if image generation is unavailable?",
                "The panel shows a short message and stays usable. Wait a "
                "moment and press Generate again, or try one of the example "
                "photos on the page first.",
            ),
        ],
        "cta": {
            "title": "Ready to see your house in a new colour?",
            "body": "Upload a photo, pick a colour story and a finish, and preview the new facade.",
            "button": "Try Exterior Paint Visualizer now",
        },
        "studio_link": None,
    },
    "/features/tools/patio-design": {
        # Patio Design (section 7 of 8). Owner images, 25 Dec 2026.
        # Patio-A is ONE 15-member same-scene set: the old "patio I" (4)
        # and "patio J" (3) are the same high-angle dusk viewpoint
        # (curved sectional + round fire pit left, dining centre, grill
        # island right, white-column pergola, French doors, string
        # lights). Style has 7 filled tiles (Minimalist GAP); Type has 2
        # (5 GAP); Surface has 4 (3 GAP); Features has 7 (Water Feature
        # GAP). No true before/after pair, so slider is None.
        "hero_title": "Turn Backyard Photos into AI Patio Designs",
        "hero_section_title": "AI Patio Design — Create a Patio Design in Seconds",
        "hero_accent": "Create a Patio Design",
        "hero_lead": (
            "Upload a photo of your backyard and turn it into a patio design — pick the type, style and features, previewed on your own patio."
        ),
        "hero_image": "img/tools/user-patio-modern.webp",
        "hero_alt": "Backyard patio at dusk with a curved sectional and round stone fire pit, a dining table, an outdoor kitchen with a steel grill and a white-column pergola",
        "hero_section_image": "img/tools/user-patio-section-wood.webp",
        "hero_section_alt": "Wood-clad house with a covered patio, a sectional sofa and a dining table under a rattan pendant",
        "panel_title": "Plan your patio",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your backyard",
            "hint": "JPG, PNG or WebP. Show the house wall, the doors and the area for the patio.",
        },
        "groups": [
            {
                "id": "patio-type",
                "label": "Patio Type",
                "options": [
                    "Fire Pit",
                    "Multi-Purpose"
                ],
                "default": "Fire Pit",
                "modal": {
                    "id": "patio-type-modal",
                    "title": "Patio Type",
                    "tiles": [
                        {
                            "label": "Fire Pit",
                            "image": "img/tools/user-patio-type-firepit.webp",
                            "alt": "The same patio at dusk, fire pit and sectional close-up"
                        },
                        {
                            "label": "Multi-Purpose",
                            "image": "img/tools/user-patio-type-multipurpose.webp",
                            "alt": "The same patio at night with an L-shaped sofa"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {
                "id": "style",
                "label": "Select Style",
                "options": [
                    "Modern",
                    "Rustic",
                    "Mediterranean",
                    "Coastal",
                    "Traditional",
                    "Contemporary",
                    "Farmhouse"
                ],
                "default": "Modern",
                "modal": {
                    "id": "patio-style-modal",
                    "title": "Select Style",
                    "tiles": [
                        {
                            "label": "Modern",
                            "image": "img/tools/user-patio-modern.webp",
                            "alt": "The same patio in a modern white style — white pergola columns, gravel ground, dark French doors"
                        },
                        {
                            "label": "Rustic",
                            "image": "img/tools/user-patio-rustic.webp",
                            "alt": "The same patio in a rustic style — wood-beam pergola, stone-flagstone ground, cross-back wooden chairs"
                        },
                        {
                            "label": "Mediterranean",
                            "image": "img/tools/user-patio-mediterranean.webp",
                            "alt": "The same patio in a Mediterranean style — arched stucco loggia, terracotta tile floor, olive and lemon trees"
                        },
                        {
                            "label": "Coastal",
                            "image": "img/tools/user-patio-firepit-evening.webp",
                            "alt": "The same patio in a coastal style — fire pit and dining table at dusk with string lights"
                        },
                        {
                            "label": "Traditional",
                            "image": "img/tools/user-patio-classic.webp",
                            "alt": "The same patio in a traditional style — white double French doors, stone-tile ground, boxwood hedges"
                        },
                        {
                            "label": "Contemporary",
                            "image": "img/tools/user-patio-contemporary.webp",
                            "alt": "The same patio in a contemporary style at dusk"
                        },
                        {
                            "label": "Farmhouse",
                            "image": "img/tools/user-patio-farmhouse.webp",
                            "alt": "The same patio in a farmhouse style at dusk"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {
                "id": "surface",
                "label": "Surface",
                "options": [
                    "Natural Stone",
                    "Concrete Pavers",
                    "Porcelain Tile",
                    "Wood Deck"
                ],
                "default": "Natural Stone",
                "modal": {
                    "id": "patio-surface-modal",
                    "title": "Surface",
                    "tiles": [
                        {
                            "label": "Natural Stone",
                            "image": "img/tools/user-patio-stone-paving.webp",
                            "alt": "The same patio with a natural stone paved floor"
                        },
                        {
                            "label": "Concrete Pavers",
                            "image": "img/tools/user-patio-surface-concrete-pavers.webp",
                            "alt": "The same patio with light-grey concrete pavers"
                        },
                        {
                            "label": "Porcelain Tile",
                            "image": "img/tools/user-patio-surface-porcelain-tile.webp",
                            "alt": "The same patio with light-grey porcelain tile pavers"
                        },
                        {
                            "label": "Wood Deck",
                            "image": "img/tools/user-patio-surface-wood-deck.webp",
                            "alt": "The same patio with a wood plank deck floor, same furniture and viewpoint"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {"id": "furniture", "label": "Furniture",
             "options": ["Sofas", "Dining Sets", "Fire Pits", "Loungers"],
             "default": "Sofas"},
            {"id": "lighting", "label": "Lighting",
             "options": ["String Lights", "Lanterns", "Path Lights", "Uplights"],
             "default": "String Lights"},
            {
                "id": "features",
                "label": "Features",
                "options": [
                    "Fire Pit",
                    "Pergola",
                    "Hot Tub",
                    "Seating Wall",
                    "BBQ Station",
                    "Planters",
                    "Outdoor Lighting"
                ],
                "default": "None",
                "modal": {
                    "id": "patio-features-modal",
                    "title": "Features",
                    "tiles": [
                        {
                            "label": "Fire Pit",
                            "image": "img/tools/user-patio-firepit-closeup.webp",
                            "alt": "Round stone fire pit close-up with a sofa and flagstone at dusk"
                        },
                        {
                            "label": "Pergola",
                            "image": "img/tools/user-patio-feature-pergola.webp",
                            "alt": "Close-up of the patio's own white pergola with vines and string lights"
                        },
                        {
                            "label": "Hot Tub",
                            "image": "img/tools/user-patio-feature-hottub.webp",
                            "alt": "Hot tub on a patio at night with lights and patio furniture"
                        },
                        {
                            "label": "Seating Wall",
                            "image": "img/tools/user-patio-stone-firepit.webp",
                            "alt": "Stone fire-pit patio with four swivel chairs and a curved stone bench wall in daylight"
                        },
                        {
                            "label": "BBQ Station",
                            "image": "img/tools/user-patio-kitchen-dusk.webp",
                            "alt": "Stone patio at dusk with an outdoor kitchen and grill, dining table and fire bowl"
                        },
                        {
                            "label": "Planters",
                            "image": "img/tools/user-patio-feature-planters.webp",
                            "alt": "Rust planters with olive trees on a patio"
                        },
                        {
                            "label": "Outdoor Lighting",
                            "image": "img/tools/user-patio-modern.webp",
                            "alt": "The same dusk patio with string lights (the competitor reuses this image for Outdoor Lighting)"
                        }
                    ],
                    "pick": "element",
                    "button_label": "Choose"
                }
            },
        ],
        "selects": [
            {"id": "layout", "label": "Layout",
             "options": ["L-Shaped", "Rectangular", "Square", "Curved", "Multi-Level"]},
            {"id": "sunlight", "label": "Sunlight",
             "options": ["Full Sun", "Partial Shade", "Full Shade"]},
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-patio-modern.webp",
                "Backyard patio at dusk with a curved sectional and round stone fire pit, a dining table, an outdoor kitchen with a steel grill and a white-column pergola",
                "Modern patio with a fire pit",
            ),
            (
                "img/tools/user-patio-mediterranean.webp",
                "The same patio in a Mediterranean style — arched stucco loggia, terracotta tile floor, olive and lemon trees",
                "Mediterranean patio with a loggia",
            ),
        ],
        "prompt_template": (
            "Design this {patio-type} patio in {style} style with a "
            "{surface} surface, {furniture} and {lighting}, a {layout} "
            "layout in {sunlight}. Features to include: {features}. Keep "
            "the house wall, doors and the route to the garden."
        ),
        "photo_preset": ("outdoor-design", "Patio design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What patio design on this page covers",
            "eyebrow": "PATIO DESIGN",
            "headline": "Turn Backyard Photos into AI <span class=\"cap-red\">Patio</span> Designs",
            "items": [
                (
                    "One patio, seven styles",
                    "Modern, Rustic, Mediterranean, Coastal, Traditional, "
                    "Contemporary and Farmhouse — the same patio design in "
                    "seven styles, so the style is the only thing that "
                    "changes.",
                ),
                (
                    "Furniture and lighting with it",
                    "Pick the seating and the lights with the style, so the "
                    "patio reads as one design, not separate pieces.",
                ),
                (
                    "The house wall stays put",
                    "The concept keeps the wall, the doors and the route to "
                    "the garden, so the patio fits the house it belongs to.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real patio photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the patio at night from above —
            # curved sectional, fire pit, dining table and grill under
            # the vine pergola: the one patio (kept from the old
            # legacy image). Row 2 the black dining set with lanterns
            # and string lights — seating and lights as one design.
            # Row 3 the grey-paver patio at dusk — house wall, French
            # doors and route to the garden all visible (kept from
            # the old legacy image_after). Rows 1 and 3 appear nowhere
            # else after the backyard page drops its legacy use of
            # row 1; row 2 is unused anywhere else in the file. The
            # stone bench photo (user-patio-seating-wall.webp) is NOT
            # used here: it is the same photo as user-gardenland-
            # bench.webp, which serves the garden-landscape page's
            # row 1. Aspects measured with PIL: all three 1.333,
            # spread 1.000 — the wide lighting shot (outdoor-lighting
            # 1.778) was swapped out so the three rows display at
            # matching heights. Full image, natural aspect. Bullets
            # drawn only from each row's own copy; no new words. No
            # captions (no figcaption in the competitor rows).
            "images": [
                ("img/tools/user-patio-aerial-night.webp",
                 "Aerial view of the patio at night with a curved sectional, a fire pit, a dining table and a grill under a vine pergola",
                 ""),
                ("img/tools/user-patio-dining.webp",
                 "Patio at night with a black dining set, a curved sectional, a fire pit and string lights",
                 ""),
                ("img/tools/user-patio-dusk-grey.webp",
                 "A different patio with grey pavers, a dining table and string lights at dusk",
                 ""),
            ],
            "bullets": [
                ["Modern, Rustic, Mediterranean, Coastal, Traditional, Contemporary and Farmhouse",
                 "The same patio design in seven styles",
                 "So the style is the only thing that changes"],
                ["Pick the seating and the lights with the style",
                 "So the patio reads as one design",
                 "Not separate pieces"],
                ["The concept keeps the wall, the doors and the route to the garden",
                 "So the patio fits the house",
                 "It belongs to"],
            ],
            "icons": ["palette", "sparkle", "scan"],
        },
        "why": {
            "title": "Why plan the patio before paving",
            "items": [
                (
                    "The same patio, seven moods",
                    "A white pergola and a terracotta loggia feel nothing "
                    "alike at dusk. See all seven on the same patio first.",
                ),
                (
                    "Seating out of the main path",
                    "Place seating where people can sit without blocking "
                    "the route from the back door.",
                ),
                (
                    "Light it for the evening",
                    "String lights, lanterns and path lights each change "
                    "the patio after dark. Choose before the paving goes in.",
                ),
                (
                    "Fire pit or dining table first",
                    "Both fit the same patio on paper. On your own photo, "
                    "the difference is obvious.",
                ),
                (
                    "Compare before you commit",
                    "Generate two styles on the same photo and keep the one "
                    "that fits the house and the garden.",
                ),
                (
                    "A brief a builder can use",
                    "The original photo, the concept and your notes about "
                    "the route to the garden make the scope clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your patio online",
            "items": [
                (
                    "Upload your backyard photo",
                    "Show the house wall, the doors and the area for the "
                    "patio, in daylight.",
                ),
                (
                    "Pick a style, furniture and lighting",
                    "Choose one of the seven patio styles, then the seating "
                    "and the lights to go with it.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo, including the route to the garden.",
                ),
            ],
        },
        # Patio articles to try (25 Dec 2026, owner images): three single
        # patio photos, each a different patio — never pairs.
        "styles": {
            "title": "More patios to try",
            "tiles": [
                ("img/tools/user-patio-modern-chaise.webp", "Modern patio with chaise",
                 "Modern white house patio with a chaise daybed and an olive tree"),
                ("img/tools/user-patio-paver-courtyard.webp", "Paver courtyard",
                 "Modern courtyard at dusk with a paver grid, a bowl water feature and trees"),
                ("img/tools/user-patio-article-terrace.webp", "Rooftop terrace at dusk",
                 "Rooftop terrace at dusk with a fire pit, a sofa and a dining table under a white pergola, with a coast view"),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscape Design",
                    "Plan paths and planting for the front or back yard.",
                    "img/tools/user-landscape-boxy-after.webp",
                    "/features/landscaping",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-backyard-firepit-patio.webp",
                    "/use/ai-backyard-design",
                ),
                (
                    "Deck Design",
                    "Plan a deck with a board material and a railing style.",
                    "img/tools/user-deck-dark-glass.webp",
                    "/features/tools/deck-design",
                ),
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-exterior-style-split.webp",
                    "/features/exterior-design",
                ),
            ],
        },
        "faq": [
            (
                "Is patio design free?",
                "Yes. Upload a backyard photo and generate a patio concept "
                "without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The house wall, the doors and the area for the patio, in "
                "one daylight photo.",
            ),
            (
                "Can I use my own backyard photo?",
                "Yes — upload a photo of your backyard showing the house "
                "wall and the patio area, and the concept is generated from "
                "that photo.",
            ),
            (
                "What is the difference between the seven styles?",
                "The same patio design in seven styles: a modern white "
                "pergola, a rustic wood pergola, a Mediterranean loggia, "
                "a coastal patio, a traditional patio with white French "
                "doors, a contemporary patio and a farmhouse patio.",
            ),
            (
                "Does the concept check drainage or load limits?",
                "No. Confirm drainage, ground conditions and any load "
                "requirements before building anything heavy.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your patio?",
            "body": "Upload a photo of your backyard and try a patio style, furniture and lighting.",
            "button": "Try Patio Design now",
        },
        "studio_link": None,
    },
    "/features/tools/deck-design": {
        # Deck Design (section 8 of 8). Owner images, 25 Dec 2026.
        # The style picker is a VERIFIED same-deck set: three renders of
        # one deck (same white flat-roof house, same deck footprint and
        # steps, same hedge and sunlit tree, same sunset) — white deck
        # with a black metal railing, warm wood deck with a terracotta
        # pergola, dark grey deck with a glass railing. Verified by
        # direct viewing. Material (7) and Railing Styles (5) are ALSO
        # verified same-deck sets, from the 12 new images the owner sent
        # 26 Dec 2026 (exterior-2026-12-25-new12/): the same modern
        # two-storey house and the same wooden deck from the same
        # viewpoint — 7 finishes (Ipe dark brown, Cedar warm
        # orange-brown, Redwood reddish-brown, Composite light grey,
        # PVC pale grey-white, Pine pale yellow, Bamboo light tan) and
        # 5 railings (Glass, Cable, Wood, Metal, No Railing) on warm
        # cedar boards. All 12 viewed directly and converted to WebP.
        # Defaults per the owner's screenshot: Cedar and No Railing.
        # No true before/after pair, so slider is None.
        "hero_title": "Design Your Dream Deck with AI",
        "hero_section_title": "AI Deck Design — Create a Deck Design in Seconds",
        "hero_accent": "Create a Deck Design",
        "hero_lead": (
            "Upload a photo of your backyard and design the deck — style, material, railing, board direction and level, previewed on your own deck."
        ),
        "hero_image": "img/tools/user-deck-dark-glass.webp",
        "hero_alt": "Modern white house with a dark grey deck, frameless glass railing and a grey sectional sofa at sunset",
        "hero_section_image": "img/tools/user-deck-sunken-firepit.webp",
        "hero_section_alt": "Modern white house with a wooden deck and a sunken circular fire-pit seating area at sunset",
        "panel_title": "Plan your deck",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your backyard",
            "hint": "JPG, PNG or WebP. Show the house wall, the doors and the area for the deck.",
        },
        "groups": [
            {
                "id": "style",
                "label": "Select Style",
                "options": [
                    "Modern White",
                    "Warm Timber",
                    "Dark Contemporary"
                ],
                "default": "Dark Contemporary",
                "modal": {
                    "id": "deck-style-modal",
                    "title": "Select Style",
                    "tiles": [
                        {
                            "label": "Modern White",
                            "image": "img/tools/user-deck-white.webp",
                            "alt": "The same deck in white — white-painted boards, a black metal railing and a wood picnic table"
                        },
                        {
                            "label": "Warm Timber",
                            "image": "img/tools/user-deck-warmwood.webp",
                            "alt": "The same deck in warm wood — reddish-brown boards, a terracotta arched pergola and an olive tree"
                        },
                        {
                            "label": "Dark Contemporary",
                            "image": "img/tools/user-deck-dark-glass.webp",
                            "alt": "The same deck in dark grey — dark boards, a frameless glass railing and a grey sectional sofa"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {
                "id": "material",
                "label": "Material",
                "options": ["Ipe", "Cedar", "Redwood", "Composite", "PVC", "Pine", "Bamboo"],
                "default": "Cedar",
                "modal": {
                    "id": "deck-material-modal",
                    "title": "Material",
                    "tiles": [
                        {
                            "label": "Ipe",
                            "image": "img/tools/user-deck-material-ipe.webp",
                            "alt": "The same deck with dark brown Ipe boards, no railing on the main deck"
                        },
                        {
                            "label": "Cedar",
                            "image": "img/tools/user-deck-material-cedar.webp",
                            "alt": "The same deck with warm orange-brown cedar boards, no railing on the main deck"
                        },
                        {
                            "label": "Redwood",
                            "image": "img/tools/user-deck-material-redwood.webp",
                            "alt": "The same deck with reddish-brown redwood boards, no railing on the main deck"
                        },
                        {
                            "label": "Composite",
                            "image": "img/tools/user-deck-material-composite.webp",
                            "alt": "The same deck with light grey composite boards, no railing on the main deck"
                        },
                        {
                            "label": "PVC",
                            "image": "img/tools/user-deck-material-pvc.webp",
                            "alt": "The same deck with pale grey-white PVC boards, no railing on the main deck"
                        },
                        {
                            "label": "Pine",
                            "image": "img/tools/user-deck-material-pine.webp",
                            "alt": "The same deck with pale yellow pine boards, no railing on the main deck"
                        },
                        {
                            "label": "Bamboo",
                            "image": "img/tools/user-deck-material-bamboo.webp",
                            "alt": "The same deck with light tan bamboo boards, no railing on the main deck"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {
                "id": "railing",
                "label": "Railing Style",
                "options": [
                    "Glass",
                    "Cable",
                    "Wood",
                    "Metal",
                    "No Railing"
                ],
                "default": "No Railing",
                "modal": {
                    "id": "deck-railing-modal",
                    "title": "Railing Style",
                    "tiles": [
                        {
                            "label": "Glass",
                            "image": "img/tools/user-deck-railing-glass.webp",
                            "alt": "The same deck with clear glass panel railings on warm cedar boards"
                        },
                        {
                            "label": "Cable",
                            "image": "img/tools/user-deck-railing-cable.webp",
                            "alt": "The same deck with horizontal cable railings and a wooden top rail on warm cedar boards"
                        },
                        {
                            "label": "Wood",
                            "image": "img/tools/user-deck-railing-wood.webp",
                            "alt": "The same deck with wooden baluster railings on warm cedar boards"
                        },
                        {
                            "label": "Metal",
                            "image": "img/tools/user-deck-railing-metal.webp",
                            "alt": "The same deck with black metal railings on warm cedar boards"
                        },
                        {
                            "label": "No Railing",
                            "image": "img/tools/user-deck-railing-none.webp",
                            "alt": "The same deck with no railing on the main deck, warm cedar boards, open to the lawn"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                },
            },
            {"id": "board-direction", "label": "Board Direction",
             "options": ["Horizontal", "Vertical", "Diagonal", "Herringbone"],
             "default": "Horizontal"},
            {"id": "deck-levels", "label": "Deck Levels",
             "options": ["Ground", "Single", "Multi"],
             "default": "Single"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-deck-dark-glass.webp",
                "Modern white house with a dark grey deck, frameless glass railing and a grey sectional sofa at sunset",
                "Dark deck with a glass railing",
            ),
            (
                "img/tools/user-deck-white.webp",
                "Modern white house with a white deck, black metal railing and a wood picnic table at sunset",
                "White deck with a metal railing",
            ),
        ],
        "prompt_template": (
            "Design this deck in {style} style with {material} boards, "
            "{railing} railing, {board-direction} board direction and a "
            "{deck-levels} level, keeping the house wall, doors and the "
            "route to the lawn."
        ),
        "photo_preset": ("outdoor-design", "Deck design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What deck design on this page covers",
            "eyebrow": "DECK DESIGN",
            "headline": "Design Your Dream <span class=\"cap-red\">Deck</span> with AI",
            "items": [
                (
                    "One deck, three styles",
                    "Modern White, Warm Timber and Dark Contemporary — the "
                    "same deck in three finishes, so the finish is the only "
                    "thing that changes.",
                ),
                (
                    "Seven materials, five railings",
                    "Pick the board material and the railing style with the "
                    "deck style, plus the board direction and the level.",
                ),
                (
                    "The house wall stays put",
                    "The concept keeps the wall, the doors and the route to "
                    "the lawn, so the deck fits the house it belongs to.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real deck photo per row (Dec 2026, alternating
            # image+text rows), all the same deck from the same
            # viewpoint. Row 1 the Warm Timber style render — warm
            # boards, terracotta pergola, olive tree in pots: one of
            # the three named finishes. Row 2 the white-baluster deck
            # — white railings and wood boards, the railing style is
            # the subject. Row 3 the empty deck by the house wall —
            # open wood front door, bench and planters, steps to the
            # lawn. Row 1 is a style tile in this page's style modal;
            # rows 2 and 3 are unused anywhere else in the file.
            # Aspects measured with PIL: all three 1.333, spread
            # 1.000. Full image, natural aspect. Bullets drawn only
            # from each row's own copy; no new words. No captions (no
            # figcaption in the competitor rows).
            "images": [
                ("img/tools/user-deck-warmwood.webp",
                 "Warm timber deck with a terracotta pergola, an olive tree in pots and a bistro set",
                 ""),
                ("img/tools/user-deck-white-baluster.webp",
                 "White house deck with white baluster railings, wicker chairs and flower boxes",
                 ""),
                ("img/tools/user-deck-entry.webp",
                 "Empty warm timber deck by the house wall with an open wood front door, a bench and planters",
                 ""),
            ],
            "bullets": [
                ["Modern White, Warm Timber and Dark Contemporary",
                 "The same deck in three finishes",
                 "So the finish is the only thing that changes"],
                ["Pick the board material and the railing style",
                 "With the deck style",
                 "Plus the board direction and the level"],
                ["The concept keeps the wall, the doors and the route to the lawn",
                 "So the deck fits the house",
                 "It belongs to"],
            ],
            "icons": ["palette", "sparkle", "scan"],
        },
        "why": {
            "title": "Why plan the deck before building",
            "items": [
                (
                    "The finish changes the whole deck",
                    "A white deck, a warm wood deck and a dark deck feel "
                    "nothing alike at sunset. See all three on the same deck.",
                ),
                (
                    "Railing changes the view",
                    "Glass, cable, wood, metal or no railing each frame the "
                    "garden differently. Choose before the boards go down.",
                ),
                (
                    "Board direction sets the lines",
                    "Horizontal, vertical, diagonal or herringbone boards "
                    "pull the eye in different directions. Try each one.",
                ),
                (
                    "Ground, single or multi-level",
                    "A level deck and a stepped deck suit different yards. "
                    "Check the steps against the lawn and the door.",
                ),
                (
                    "Compare before you commit",
                    "Generate two styles on the same photo and keep the one "
                    "that fits the house and the garden.",
                ),
                (
                    "A brief a builder can use",
                    "The original photo, the concept and your notes about "
                    "the route to the lawn make the scope clear.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your deck online",
            "items": [
                (
                    "Upload your backyard photo",
                    "Show the house wall, the doors and the area for the "
                    "deck, in daylight.",
                ),
                (
                    "Pick a style, material and railing",
                    "Choose one of the three deck styles, then the board "
                    "material, the railing, the board direction and the level.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo, including the steps to the lawn.",
                ),
            ],
        },
        # More decks to try (25 Dec 2026, owner images): six single
        # deck photos, each a different deck — never pairs.
        "styles": {
            "title": "More decks to try",
            "tiles": [
                ("img/tools/user-deck-kitchen.webp", "Outdoor kitchen deck",
                 "Modern white house rear deck with an outdoor kitchen and bar, warm reddish-brown boards at golden hour"),
                ("img/tools/user-deck-dining.webp", "Dining deck",
                 "The same house rear deck with light pale-wood boards, a dining set and a grey sofa at golden hour"),
                ("img/tools/user-deck-dining2.webp", "Dining deck at dusk",
                 "Modern white house rear deck with an outdoor dining set, warm medium-brown boards and a tall hedge at sunset"),
                ("img/tools/user-deck-glass-blackhouse.webp", "Glass railing deck",
                 "Modern black house with a large wood deck, glass railing, fire bowl and dining set at sunset"),
                ("img/tools/user-deck-woodrailing-night.webp", "Wood railing deck at night",
                 "Wood deck with a wood slat railing, stone fire pit, string lights and wicker sofas at night"),
                ("img/tools/user-deck-curved-honey.webp", "Curved deck",
                 "Curved warm-honey wood deck with no railing off a white modern house, seen from above in sun"),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Patio Design",
                    "A paved patio with seating, shade and a fire pit.",
                    "img/tools/user-patio-sunken-flagstone.webp",
                    "/features/tools/patio-design",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/user-deck-firetable.webp",
                    "/use/ai-backyard-design",
                ),
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-deck-black-timber.webp",
                    "/features/exterior-design",
                ),
            ],
        },
        "faq": [
            (
                "Is deck design free?",
                "Yes. Upload a backyard photo and generate a deck concept "
                "without an account or a payment.",
            ),
            (
                "What should I show in the photo?",
                "The house wall, the doors and the area for the deck, in "
                "one daylight photo.",
            ),
            (
                "Can I use my own backyard photo?",
                "Yes — upload a photo of your backyard showing the house "
                "wall and the deck area, and the concept is generated from "
                "that photo.",
            ),
            (
                "What is the difference between the three styles?",
                "The same deck in three finishes: white boards with a black "
                "metal railing, warm wood boards with a terracotta pergola, "
                "and dark boards with a glass railing.",
            ),
            (
                "Does the concept check load or railing rules?",
                "No. Confirm load limits, railing heights and local rules "
                "with a professional before building.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to plan your deck?",
            "body": "Upload a photo of your backyard and try a deck style, material, railing and level.",
            "button": "Try Deck Design now",
        },
        "studio_link": None,
    },
    "/features/exterior-design": {
        # Home Exterior Design (section 1 of 8). Owner images, 25 Dec 2026.
        # No TRUE facade before/after pair exists in separate files, so
        # slider is None. The preview is a split composite in ONE file
        # (plain white gable vs cedar wood gable on the same house) —
        # shown whole, never split. The Design Style popup has 31 tiles in
        # the competitor; 19 are filled here (each a different house front,
        # style EXAMPLES, not one house) and 12 are GAP (Bohemian, Dutch
        # Colonial Revival, Industrial, International, Painted Brick, Ranch,
        # Red Brick, Tudor, Victorian, Minimalist, Traditional, Wood Accents
        # — the last three moved to Garden/Landscape where they match
        # exactly). Section 1/2 placed; Section 3 GAP.
        "hero_title": "Design Your Dream Home Exterior",
        "hero_lead": (
            "Upload a photo of your house and redesign the facade with AI — a new style, cladding and porch, previewed before you change a thing."
        ),
        "hero_image": "img/tools/user-exterior-style-split.webp",
        "hero_alt": "The same cream two-storey house front, split down the middle — plain white siding and porch on the left, warm cedar wood gable and wood porch on the right",
        "hero_section_image": "img/tools/user-exterior-section-forest.webp",
        "hero_section_alt": "Modern white, wood and stone house at dusk in a forest, with a stone patio and a fire pit",
        "panel_title": "Redesign your exterior",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your house",
            "hint": "JPG, PNG or WebP. A straight-on daytime photo works best.",
        },
        "groups": [
            {
                "id": "style",
                "label": "Facade style",
                "options": [
                    "Modern",
                    "Contemporary",
                    "Scandinavian",
                    "Modern Farmhouse",
                    "Mediterranean",
                    "French Country",
                    "Japanese Modern",
                    "Mid-Century Modern",
                    "Chalet",
                    "Colonial",
                    "Corporate building",
                    "Craftsman",
                    "Elegant",
                    "Glass House",
                    "Greek Revival",
                    "Modern Blend",
                    "Portuguese",
                    "Retreat",
                    "Stone Clad"
                ],
                "default": "Modern",
                "modal": {
                    "id": "exterior-style-modal",
                    "title": "Facade style",
                    "tiles": [
                        {
                            "label": "Modern",
                            "image": "img/tools/user-exterior-modern.webp",
                            "alt": "Modern white cubic two-storey house with floor-to-ceiling glass and a front garden"
                        },
                        {
                            "label": "Contemporary",
                            "image": "img/tools/user-exterior-contemporary.webp",
                            "alt": "Modern flat-roof black-and-concrete house with a Zen front garden, sculpted pine and dark gravel"
                        },
                        {
                            "label": "Scandinavian",
                            "image": "img/tools/user-exterior-scandinavian.webp",
                            "alt": "Wood and white house with a black metal roof in a birch forest at dusk"
                        },
                        {
                            "label": "Modern Farmhouse",
                            "image": "img/tools/user-exterior-farmhouse.webp",
                            "alt": "Two-storey white modern farmhouse with black trim, a black garage door and a gabled entry porch"
                        },
                        {
                            "label": "Mediterranean",
                            "image": "img/tools/user-exterior-mediterranean.webp",
                            "alt": "Mediterranean two-storey stucco house with a terracotta tile roof, arched windows and an arched wood front door"
                        },
                        {
                            "label": "French Country",
                            "image": "img/tools/user-exterior-french-country.webp",
                            "alt": "Stone French farmhouse with a terracotta roof, green shutters and roses"
                        },
                        {
                            "label": "Japanese Modern",
                            "image": "img/tools/user-exterior-japanese-modern.webp",
                            "alt": "Japanese black-wood house with shoji screens and a zen garden at dusk (an exterior, not the competitor's interior shoji room)"
                        },
                        {
                            "label": "Mid-Century Modern",
                            "image": "img/tools/user-exterior-midcentury.webp",
                            "alt": "Single-storey desert-modern house with glass walls, a flat roof, cacti and gravel"
                        },
                        {
                            "label": "Chalet",
                            "image": "img/tools/user-exterior-chalet.webp",
                            "alt": "Wooden alpine chalet with a steep snow-covered roof, snow and balconies"
                        },
                        {
                            "label": "Colonial",
                            "image": "img/tools/user-exterior-colonial.webp",
                            "alt": "Two-storey red-brick Colonial house with a blue front door, white portico columns and black shutters"
                        },
                        {
                            "label": "Corporate building",
                            "image": "img/tools/user-exterior-corporate.webp",
                            "alt": "Modern glass office tower with a plaza fountain and people, in daylight"
                        },
                        {
                            "label": "Craftsman",
                            "image": "img/tools/user-exterior-craftsman.webp",
                            "alt": "Two-storey cedar-shingle Craftsman house with a wide front porch and stone columns"
                        },
                        {
                            "label": "Elegant",
                            "image": "img/tools/user-exterior-elegant.webp",
                            "alt": "Large Mediterranean villa with an arched loggia and a pool in daylight"
                        },
                        {
                            "label": "Glass House",
                            "image": "img/tools/user-exterior-glass-house.webp",
                            "alt": "Modern hillside house with full glass walls, glass railings, a fire-pit patio and an ocean view at dusk"
                        },
                        {
                            "label": "Greek Revival",
                            "image": "img/tools/user-exterior-greek-revival.webp",
                            "alt": "White mansion with tall white columns, a portico, a formal garden and a fountain"
                        },
                        {
                            "label": "Modern Blend",
                            "image": "img/tools/user-exterior-modern-blend.webp",
                            "alt": "Modern house front at dusk, white stucco with wood cladding and LED steps"
                        },
                        {
                            "label": "Portuguese",
                            "image": "img/tools/user-exterior-portuguese.webp",
                            "alt": "Spanish/Mediterranean stucco porch with a terracotta tile roof and a swing chair at golden hour"
                        },
                        {
                            "label": "Retreat",
                            "image": "img/tools/user-exterior-retreat.webp",
                            "alt": "Modern white two-storey house deep in dense woodland with a flagstone path at dusk"
                        },
                        {
                            "label": "Stone Clad",
                            "image": "img/tools/user-exterior-stone-clad.webp",
                            "alt": "Grand stone and shingle house with a full stone facade, a portico and a courtyard at dusk"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
            {"id": "material", "label": "Cladding material",
             "options": ["Stucco", "Brick", "Wood Siding", "Stone Veneer", "Fiber Cement", "Metal"],
             "default": "Stucco"},
            {"id": "porch", "label": "Porch and entry",
             "options": ["Front Porch", "Portico", "Covered Entry", "Open Steps"],
             "default": "Front Porch"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-exterior-style-split.webp",
                "The same cream two-storey house front, split down the middle — plain white siding and porch on the left, warm cedar wood gable and wood porch on the right",
                "Plain white gable vs cedar wood gable",
            ),
            (
                "img/tools/user-exterior-colonial.webp",
                "Two-storey red-brick Colonial house with a blue front door, white portico columns and black shutters",
                "Red-brick Colonial front",
            ),
        ],
        "prompt_template": (
            "Redesign this house exterior in {style} style with {material} "
            "cladding and a {porch}, keeping the window and door openings "
            "and the roofline."
        ),
        "photo_preset": ("outdoor-design", "House exterior"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What home exterior design on this page covers",
            "eyebrow": "HOME EXTERIOR DESIGN",
            "headline": "Redesign your home's <span class=\"cap-red\">exterior</span> in minutes",
            "items": [
                (
                    "Nineteen facade styles to compare",
                    "Modern, Contemporary, Scandinavian, Modern Farmhouse, "
                    "Mediterranean, French Country, Japanese Modern, "
                    "Mid-Century Modern, Chalet, Colonial, Corporate, "
                    "Craftsman, Elegant, Glass House, Greek Revival, Modern "
                    "Blend, Portuguese, Retreat and Stone Clad — each one a "
                    "different house front, so the style is the choice.",
                ),
                (
                    "Cladding and porch, chosen together",
                    "Pick the material and the entry treatment with the "
                    "style, so the front reads as one design, not three "
                    "separate choices.",
                ),
                (
                    "Openings and roofline stay put",
                    "The concept keeps the windows, doors and roof where "
                    "they are, so the result is still recognisably your house.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real exterior photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the French chateau front with
            # fountain and cobblestone court — one of the nineteen
            # facade styles (kept from the old legacy image). Row 2
            # the white farmhouse — white cladding and a gabled entry
            # porch with black posts, cladding and porch chosen
            # together. Row 3 the red-brick Colonial — white portico,
            # blue door, black shutters, windows, doors and roof all
            # in place. Rows 2 and 3 are style tiles on this page
            # (row 3 is also the page's example image). Aspects
            # measured with PIL: all three 1.333, spread 1.000 — the
            # portrait entry-lavender (0.750) and the square
            # mansion-fountain (1.000) were swapped out so the three
            # rows display at matching heights. Full image, natural
            # aspect. Bullets drawn only from each row's own copy; no
            # new words. No captions (no figcaption in the competitor
            # rows).
            "images": [
                ("img/tools/user-exterior-section-chateau.webp",
                 "French chateau front with a fountain and a cobblestone court at dusk",
                 ""),
                ("img/tools/user-exterior-farmhouse.webp",
                 "White farmhouse with black trim, a gabled entry porch and a black garage door",
                 ""),
                ("img/tools/user-exterior-colonial.webp",
                 "Red-brick Colonial house with a white portico, a blue front door and black shutters",
                 ""),
            ],
            "bullets": [
                ["Modern, Contemporary, Scandinavian, Modern Farmhouse, Mediterranean, French Country, Japanese Modern, Mid-Century Modern, Chalet, Colonial, Corporate, Craftsman, Elegant, Glass House, Greek Revival, Modern Blend, Portuguese, Retreat and Stone Clad",
                 "Each one a different house front",
                 "So the style is the choice"],
                ["Pick the material and the entry treatment with the style",
                 "So the front reads as one design",
                 "Not three separate choices"],
                ["The concept keeps the windows, doors and roof where they are",
                 "So the result is still",
                 "Recognisably your house"],
            ],
            "icons": ["palette", "sparkle", "scan"],
        },
        "why": {
            "title": "Why try the facade on screen first",
            "items": [
                (
                    "A style name means little until you see it",
                    "Modern and Mediterranean sound close on paper and look "
                    "nothing alike on a house. See both on your own front.",
                ),
                (
                    "Keep what must stay",
                    "Openings, rooflines and the neighbours stay in the "
                    "photo, so the concept stays honest about the house.",
                ),
                (
                    "Test cladding in daylight",
                    "A material that looks good as a sample can look "
                    "different across a whole wall. Check it on the full facade.",
                ),
                (
                    "Porch and entry set the first impression",
                    "A portico, a covered entry or open steps change how "
                    "the house meets the street. Try each one.",
                ),
                (
                    "Compare before you commit",
                    "Generate two or three styles on the same photo and "
                    "keep the one that fits the street and the house.",
                ),
                (
                    "A clear brief for the builder",
                    "Take the original photo and the concept you liked to "
                    "your contractor, so the conversation starts from a "
                    "picture, not a guess.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your home exterior online",
            "items": [
                (
                    "Upload your house photo",
                    "Take a straight-on daytime photo. Note the windows, "
                    "doors and rooflines that must stay.",
                ),
                (
                    "Pick a style, a material and a porch",
                    "Choose a facade style, the cladding and the entry "
                    "treatment — or describe a custom change in your own words.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo before deciding anything.",
                ),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "AI Roof Design",
                    "Try a new roof style, shape, colour and material.",
                    "img/tools/user-exterior-roof-farmhouse.webp",
                    "/features/tools/roof-design",
                ),
                (
                    "Exterior Paint Visualizer",
                    "Repaint the facade and compare colours on the same house.",
                    "img/tools/user-exterior-paint-cottage.webp",
                    "/features/tools/exterior-paint",
                ),
                (
                    "Landscape Design",
                    "Plan paths and planting for the front or back yard.",
                    "img/tools/user-landscape-boxy-after.webp",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-exterior-section-forest.webp",
                    "/features/tools/garden-design",
                ),
            ],
        },
        "faq": [
            (
                "Is home exterior design free?",
                "Yes. Upload a house photo and generate a facade concept "
                "without an account or a payment.",
            ),
            (
                "What photo works best?",
                "A straight-on daytime photo of the whole front, with the "
                "windows, doors and roofline visible.",
            ),
            (
                "Will it keep my windows and doors where they are?",
                "The prompt asks for the openings to be kept. Always check "
                "the result against the original photo before acting on it.",
            ),
            (
                "Can I change just the porch or the cladding?",
                "Yes — pick the porch or the material in the panel and "
                "describe the single change, for example a new porch while "
                "keeping the brick and roof finishes.",
            ),
            (
                "Does a concept replace a professional check?",
                "No. Check weather exposure, fire requirements and local "
                "planning restrictions before choosing cladding or colours.",
            ),
            (
                "Where does my photo go?",
                "The photo workflow sends your photo to generate the "
                "concept. Keep your original photo alongside any concept "
                "you share.",
            ),
        ],
        "cta": {
            "title": "Ready to see your house in a new style?",
            "body": "Upload a photo of your house and try a new facade.",
            "button": "Try Home Exterior Design now",
        },
        "studio_link": None,
    },
    "/features/tools/roof-design": {
        # AI Roof Design (section 2 of 8). Owner images, 25 Dec 2026.
        # The six roof before/afters are labelled composites in SINGLE
        # files (grey shingle -> black metal; one Mediterranean shingle
        # -> terracotta). Shown whole in the styles grid below, never
        # split — so slider is None (no true pair exists as two separate
        # files; the workbench slider is a hard GAP). Design Style has 7
        # slots: Follow Original is BLANK by design (no photo), the other
        # six are filled (Modern, Traditional, Farmhouse, Mediterranean,
        # Contemporary, Rustic). The cottage has three roof-colour variants
        # (black 131507, silver 139393, terracotta 129428) — 141698 (Roof
        # Farmhouse) is a DIFFERENT cottage, not a duplicate of 131507.
        "hero_title": "Explore Different Roof Designs for Your Home",
        "hero_lead": (
            "Upload a photo of your house and try a new roof style, shape, colour and material — previewed on your own roofline before you re-roof."
        ),
        "hero_image": "img/tools/user-roof-craftsman-composite.webp",
        "hero_alt": "Craftsman bungalow roof design — old worn grey shingle roof on the left, new black standing-seam metal roof on the right",
        "hero_section_image": "img/tools/user-roof-cottage-black.webp",
        "hero_section_alt": "White clapboard cottage with a steep black standing-seam metal roof and a front porch",
        "panel_title": "Design your roof",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your house",
            "hint": "JPG, PNG or WebP. Show the whole roof and the front facade.",
        },
        "groups": [
            {
                "id": "style",
                "label": "Roof style",
                "options": [
                    "Follow Original",
                    "Modern",
                    "Traditional",
                    "Farmhouse",
                    "Mediterranean",
                    "Contemporary",
                    "Rustic"
                ],
                "default": "Follow Original",
                "modal": {
                    "id": "roof-style-modal",
                    "title": "Roof Style",
                    "tiles": [
                        {
                            "label": "Follow Original",
                            "image": None,
                            "alt": "Keep the original roof — no change"
                        },
                        {
                            "label": "Modern",
                            "image": "img/tools/user-roof-terrace-dusk.webp",
                            "alt": "Modern white and wood house with a dark low-pitched roof and a stone terrace at dusk"
                        },
                        {
                            "label": "Traditional",
                            "image": "img/tools/user-roof-colonial-portico.webp",
                            "alt": "Red-brick colonial with a white portico and a dark shingle gable roof"
                        },
                        {
                            "label": "Farmhouse",
                            "image": "img/tools/user-roof-cottage-farmhouse.webp",
                            "alt": "White cottage with a black standing-seam metal roof, a dormer and a lattice porch"
                        },
                        {
                            "label": "Mediterranean",
                            "image": "img/tools/user-roof-mediterranean-composite.webp",
                            "alt": "Mediterranean roof, shown whole — grey shingles changed to red terracotta clay tiles"
                        },
                        {
                            "label": "Contemporary",
                            "image": "img/tools/user-roof-gable-composite.webp",
                            "alt": "Contemporary roof, shown whole — grey shingles changed to a black standing-seam low-slope metal roof"
                        },
                        {
                            "label": "Rustic",
                            "image": "img/tools/user-roof-capecod-composite.webp",
                            "alt": "Cape Cod roof, shown whole — brown weathered shingles changed to dark metal (not cedar)"
                        }
                    ],
                    "pick": "option",
                    "button_label": "Choose"
                }
            },
        ],
        "selects": [
            {"id": "shape", "label": "Roof shape",
             "options": ["Gable", "Hip", "Flat", "Shed", "Mansard", "A-Frame"]},
            {"id": "colour", "label": "Roof colour",
             "options": ["Black", "Charcoal", "Gray", "Light Gray", "Brown", "Terracotta", "Red", "White"]},
            {"id": "material", "label": "Roof material",
             "options": ["Asphalt Shingles", "Metal", "Clay Tiles", "Concrete Tiles", "Slate", "Wood Shingles"]},
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": [
            (
                "img/tools/user-roof-craftsman-composite.webp",
                "Craftsman bungalow roof design — old worn grey shingle roof on the left, new black standing-seam metal roof on the right",
                "Craftsman roof — shingle to metal",
            ),
            (
                "img/tools/user-roof-cottage-silver.webp",
                "White clapboard cottage with a steep silver standing-seam metal roof and a front porch",
                "Cottage roof — silver metal",
            ),
        ],
        "prompt_template": (
            "Redesign this roof in {style} style with a {shape} shape in "
            "{colour} {material}, keeping the house facade, windows and doors."
        ),
        "photo_preset": ("outdoor-design", "Roof design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What roof design on this page covers",
            "eyebrow": "ROOF DESIGN",
            "headline": "Explore Different <span class=\"cap-red\">Roof</span> Designs for Your Home",
            "items": [
                (
                    "Style, shape, colour and material",
                    "Seven styles, six shapes, eight colours and six "
                    "materials — each choice changes the roof without "
                    "touching the facade below it.",
                ),
                (
                    "Before and after on the same house",
                    "The six roof comparisons below each show one house "
                    "with its old roof and its new roof, side by side.",
                ),
                (
                    "The facade stays put",
                    "The concept keeps the walls, windows and doors, so the "
                    "roof is judged on your house, not a showroom model.",
                ),
            ],
            # Competitor row layout (26 Dec 2026): this section opts
            # into the scoped .cap-rows-media modifier (white section,
            # H2 ~2rem, H3 ~20px plain black, red-dot bullets).
            "row_layout": "media",
            # One real roof photo per row (Dec 2026, alternating
            # image+text rows). Row 1 the white cottage with a black
            # standing-seam metal roof — style, gable shape and
            # material all visible. Row 2 the farmhouse before-and-
            # after composite — grey shingle roof, then black metal,
            # the same house side by side (the file itself is the
            # site's own comparison asset, not a collage made here).
            # Row 3 the white cottage with a silver standing-seam
            # metal roof — walls, windows and doors all in place
            # below it. No roof image is unused anywhere: row 1 is a
            # style tile, row 2 a styles-grid tile, row 3 the page's
            # example image and an explore card. Aspects measured
            # with PIL: 1.764, 1.778, 1.764 — spread 1.008, within
            # the +/-15% rule, so the three rows display at matching
            # heights; the square and 1.333 roof images
            # (colonial-portico 1.000, terrace-dusk 1.333) were
            # swapped out. Full image, natural aspect. Bullets drawn
            # only from each row's own copy; no new words. No captions
            # (no figcaption in the competitor rows).
            "images": [
                ("img/tools/user-roof-cottage-farmhouse.webp",
                 "White cottage with a black standing-seam metal roof, a dormer and a lattice porch",
                 ""),
                ("img/tools/user-roof-farmhouse-composite.webp",
                 "One farmhouse before and after — grey shingle roof, then black standing-seam metal roof",
                 ""),
                ("img/tools/user-roof-cottage-silver.webp",
                 "White cottage with a silver standing-seam metal roof and a lattice porch",
                 ""),
            ],
            "bullets": [
                ["Seven styles, six shapes, eight colours and six materials",
                 "Each choice changes the roof",
                 "Without touching the facade below it"],
                ["The six roof comparisons below",
                 "Each show one house with its old roof and its new roof",
                 "Side by side"],
                ["The concept keeps the walls, windows and doors",
                 "So the roof is judged on your house",
                 "Not a showroom model"],
            ],
            "icons": ["palette", "scan", "sparkle"],
        },
        "why": {
            "title": "Why try the roof on screen first",
            "items": [
                (
                    "A roof is most of the street view",
                    "From the street, the roof is often the largest single "
                    "surface. Its colour and shape set the whole house.",
                ),
                (
                    "Metal reads differently from shingle",
                    "A standing-seam metal roof and an asphalt shingle roof "
                    "change the same house in opposite directions. See both.",
                ),
                (
                    "Shape changes the silhouette",
                    "A gable, a hip and a flat roof give the same footprint "
                    "three different outlines. Compare them on your photo.",
                ),
                (
                    "Colour against your facade",
                    "Black, terracotta or grey each sit differently against "
                    "brick, stucco or timber. Check it on your own walls.",
                ),
                (
                    "Compare before you commit",
                    "Generate two or three roof directions on the same "
                    "photo and keep the one that fits the house.",
                ),
                (
                    "A clear brief for the roofer",
                    "Take the original photo and the roof you liked to your "
                    "contractor, so the conversation starts from a picture.",
                ),
            ],
        },
        "steps": {
            "title": "How to design your roof online",
            "items": [
                (
                    "Upload your house photo",
                    "Take a straight-on daytime photo showing the whole "
                    "roof and the front facade.",
                ),
                (
                    "Pick a style, shape, colour and material",
                    "Choose the roof direction, or keep the original style "
                    "and change only the colour or material.",
                ),
                (
                    "Generate and compare",
                    "Generate the concept and check it against the original "
                    "photo — and against the roof comparisons below.",
                ),
            ],
        },
        # Roof designs to try (25 Dec 2026, owner images): six single
        # files, each a labelled before/after comparison of one house.
        # Shown whole, never split, never paired with anything else.
        "styles": {
            "title": "Roof designs to try",
            "tiles": [
                ("img/tools/user-roof-gable-composite.webp", "Gable roof",
                 "Gable roof design — grey shingle roof on the left, black standing-seam metal roof on the right"),
                ("img/tools/user-roof-farmhouse-composite.webp", "Modern farmhouse roof",
                 "Modern farmhouse roof design — grey shingle roof on the left, black standing-seam metal roof on the right"),
                ("img/tools/user-roof-capecod-composite.webp", "Cape Cod roof",
                 "Cape Cod roof design — brown shingle roof on the left, dark grey standing-seam metal roof on the right"),
                ("img/tools/user-roof-contemporary-composite.webp", "Contemporary roof",
                 "Contemporary roof design — worn grey shingle roof on the left, dark standing-seam metal roof on the right"),
                ("img/tools/user-roof-mediterranean-composite.webp", "Mediterranean roof",
                 "Mediterranean roof design — grey shingle roof on the left, red terracotta tile roof on the right"),
                ("img/tools/user-roof-craftsman-composite.webp", "Craftsman roof",
                 "Craftsman bungalow roof design — old worn grey shingle roof on the left, new black standing-seam metal roof on the right"),
            ],
        },
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Home Exterior Design",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/user-roof-mansion-parterre.webp",
                    "/features/exterior-design",
                ),
                (
                    "Exterior Paint Visualizer",
                    "Repaint the facade and compare colours on the same house.",
                    "img/tools/user-roof-colonial-portico.webp",
                    "/features/tools/exterior-paint",
                ),
                (
                    "Landscape Design",
                    "Plan paths and planting for the front or back yard.",
                    "img/tools/user-roof-terrace-dusk.webp",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/user-roof-cottage-silver.webp",
                    "/features/tools/garden-design",
                ),
            ],
        },
        "faq": [
            (
                "Is roof design free?",
                "Yes. Upload a house photo and generate a roof concept "
                "without an account or a payment.",
            ),
            (
                "What photo works best?",
                "A straight-on daytime photo showing the whole roof and "
                "the front facade, with the windows and doors visible.",
            ),
            (
                "Will it keep my facade the way it is?",
                "The prompt asks for the facade, windows and doors to be "
                "kept. Always check the result against the original photo.",
            ),
            (
                "Can I keep the roof shape and change only the colour?",
                "Yes — pick Follow Original as the style and change the "
                "colour or the material only.",
            ),
            (
                "Does a concept replace a roofing check?",
                "No. A concept shows appearance only. A qualified roofer "
                "must check structure, pitch, drainage and local rules.",
            ),
            (
                "What do the roof comparisons below show?",
                "Each one is a single labelled image of one house with its "
                "old roof on the left and its new roof on the right.",
            ),
        ],
        "cta": {
            "title": "Ready to see a new roof on your house?",
            "body": "Upload a photo of your house and try a roof style, shape, colour and material.",
            "button": "Try AI Roof Design now",
        },
        "studio_link": None,
    },
}

PAGE_ADDITIONS = {
    "/features/tools/exterior-renovator": {
        "title": "AI Exterior Renovator",
        "summary": (
            "Renovate your house exterior from one photo: try 31 facade "
            "styles, colours and exterior details, then compare the concept "
            "with the original photo."
        ),
        "sections": (
            (
                "How it works",
                "Upload a straight-on daytime photo, pick a preset style or "
                "describe a custom edit, and compare the concept with the "
                "original from the same viewpoint.",
            ),
            (
                "What to verify",
                "Check weather exposure, fire requirements and local planning "
                "restrictions before choosing cladding or colours.",
            ),
        ),
        "action": ("Open the exterior renovator", "/features/tools/exterior-renovator"),
        "image": "features/exterior-design-after-1200.webp",
        "alt": "Renovated two-storey house exterior with stone veneer and taupe stucco",
        "related": ("/features/landscaping", "/features/exterior-design", "/features/home-addition"),
        "kind": "feature",
    },
    "/features/landscaping": {
        "title": "AI Landscaping",
        "summary": (
            "Plan paths, planting, patios and seating for the front yard or "
            "the back yard in one of twelve styles, with the maintenance "
            "level stated up front."
        ),
        "sections": (
            (
                "How it works",
                "Photograph the yard showing the boundary and the route from "
                "the house, pick the yard type and style, and generate a "
                "concept to compare with the original photo.",
            ),
            (
                "What to verify",
                "Confirm climate, mature plant sizes, soil and drainage "
                "before specifying planting or paving.",
            ),
        ),
        "action": ("Open the landscaping tool", "/features/landscaping"),
        "image": "tools/user-landscape-boxy-after.webp",
        "alt": "Landscaped modern boxy house with lawn, boxwood hedges, round trees, stone path and water channel",
        "related": ("/features/tools/garden-design", "/use/ai-backyard-design", "/features/tools/exterior-renovator"),
        "kind": "feature",
    },
    "/features/tools/garden-design": {
        "title": "AI Garden Design",
        "summary": (
            "Design a garden with planting beds, a paved patio and paths — "
            "the smaller job inside landscaping — from a photo of your garden."
        ),
        "sections": (
            (
                "How it works",
                "Photograph the beds, patio area and path, pick the focus, "
                "style and planting type, and generate a concept to compare "
                "with the original photo.",
            ),
            (
                "What to verify",
                "Confirm climate, soil, drainage and mature plant sizes with "
                "a local nursery before planting.",
            ),
        ),
        "action": ("Open the garden designer", "/features/tools/garden-design"),
        "image": "tools/user-garden-cottage-bloom.webp",
        "alt": "White cottage front garden in bloom with cherry blossom, hydrangeas and a stone path",
        "related": ("/features/landscaping", "/use/ai-backyard-design", "/features/tools/exterior-renovator"),
        "kind": "feature",
    },
    "/use/ai-backyard-design": {
        "title": "AI Backyard Design",
        "summary": (
            "Design your backyard from a photo: seating, a deck and planting "
            "with a clear route from the back door."
        ),
        "sections": (
            (
                "How it works",
                "Photograph the backyard showing the back door, trees and "
                "drainage, pick the use and style, and generate a concept to "
                "compare with the original photo.",
            ),
            (
                "What to verify",
                "Confirm drainage, ground conditions and any load or railing "
                "requirements before building anything heavy.",
            ),
        ),
        "action": ("Open the backyard designer", "/use/ai-backyard-design"),
        "image": "tools/user-backyard-firepit-patio.webp",
        "alt": "Modern single-storey white house with a stone patio, fire pit and curved sectional at dusk",
        "related": ("/features/landscaping", "/features/tools/garden-design", "/features/tools/exterior-renovator"),
        "kind": "feature",
    },
    "/features/home-addition": {
        "title": "Home Addition Visualizer",
        "summary": (
            "Use an exterior photo and a measured brief to compare a garage, "
            "room extension, covered terrace or an added storey."
        ),
        "sections": (
            (
                "Measure the connection",
                "Record the height of the existing eaves and floor, where the "
                "wall meets the new volume, and which windows and doors must "
                "remain.",
            ),
            (
                "Compare two views",
                "Keep the source photograph with each concept. Check both the "
                "street elevation and the route from the new room to the rest "
                "of the house.",
            ),
            (
                "Prepare a technical review",
                "Put the site dimensions and the preferred concept next to "
                "each other. Have a qualified professional check structure, "
                "setbacks, drainage and approvals.",
            ),
        ),
        "action": ("Open addition visualizer", "/home-addition-visualizer"),
        "image": "hero-construction.webp",
        "alt": "House under construction with exposed timber roof trusses and concrete frame",
        "related": ("/features/exterior-design", "/features/tools/exterior-renovator", "/features/floor-plan-editor"),
        "kind": "feature",
    },
    # Exterior & Landscape build, 25 Dec 2026 — owner images.
    "/features/exterior-design": {
        "title": "AI Home Exterior Design",
        "summary": (
            "Redesign your house facade from one photo: try six exterior "
            "styles, cladding materials and porch options, then compare the "
            "concept with the original photo."
        ),
        "sections": (
            (
                "How it works",
                "Upload a straight-on daytime photo, pick an exterior style, "
                "a cladding material and a porch option, and compare the "
                "concept with the original from the same viewpoint.",
            ),
            (
                "What to verify",
                "Check weather exposure, fire requirements and local planning "
                "restrictions before choosing cladding or colours.",
            ),
        ),
        "action": ("Open the exterior designer", "/features/exterior-design"),
        "image": "tools/user-exterior-style-split.webp",
        "alt": "Same cream two-storey house front in two versions: plain white gable and porch, and cedar wood gable and porch",
        "related": ("/features/tools/roof-design", "/features/tools/exterior-paint", "/features/landscaping"),
        "kind": "feature",
    },
    "/features/tools/roof-design": {
        "title": "AI Roof Design",
        "summary": (
            "Redesign your roof from one photo: try preset styles, shapes, "
            "colours and materials, then compare the concept with the "
            "original photo."
        ),
        "sections": (
            (
                "How it works",
                "Upload a photo of your roof, pick a style, a shape, a "
                "colour and a material, and compare the concept with the "
                "original from the same viewpoint.",
            ),
            (
                "What to verify",
                "Check structure, pitch, drainage and local rules before "
                "choosing a roof material or shape.",
            ),
        ),
        "action": ("Open the roof designer", "/features/tools/roof-design"),
        "image": "tools/user-roof-craftsman-composite.webp",
        "alt": "Craftsman house roof in a labelled before and after: grey shingle roof, then black metal roof",
        "related": ("/features/exterior-design", "/features/tools/exterior-paint", "/features/landscaping"),
        "kind": "feature",
    },
    "/features/tools/exterior-paint": {
        "title": "AI Exterior Paint Visualizer",
        "summary": (
            "Repaint your house facade from one photo: try colourways and "
            "finishes on the siding, trim, front door and garage door, then "
            "compare the concept with the original photo."
        ),
        "sections": (
            (
                "How it works",
                "Upload a straight-on daytime photo, pick the surface and a "
                "colour, and compare the repainted concept with the original "
                "from the same viewpoint.",
            ),
            (
                "What to verify",
                "Check the paint type against the cladding material, and "
                "compare the colour in daylight before buying paint.",
            ),
        ),
        "action": ("Open the paint visualizer", "/features/tools/exterior-paint"),
        "image": "tools/user-paint-craftsman-bluegrey.webp",
        "alt": "Craftsman house with slate blue-grey siding, cream trim and cream garage door",
        "related": ("/features/exterior-design", "/features/tools/roof-design", "/features/tools/deck-design"),
        "kind": "feature",
    },
    "/features/tools/patio-design": {
        "title": "AI Patio Design",
        "summary": (
            "Plan your patio from one photo: try four patio styles, seating "
            "and lighting, then compare the concept with the original photo."
        ),
        "sections": (
            (
                "How it works",
                "Upload a photo of your patio area, pick a style, furniture "
                "and lighting, and compare the concept with the original "
                "from the same viewpoint.",
            ),
            (
                "What to verify",
                "Confirm drainage, ground conditions and any load "
                "requirements before building a patio.",
            ),
        ),
        "action": ("Open the patio designer", "/features/tools/patio-design"),
        "image": "tools/user-patio-modern.webp",
        "alt": "Modern patio at dusk with a white pergola, curved sectional, round fire pit, dining table and grill",
        "related": ("/features/landscaping", "/use/ai-backyard-design", "/features/tools/deck-design"),
        "kind": "feature",
    },
    "/features/tools/deck-design": {
        "title": "AI Deck Design",
        "summary": (
            "Plan your deck from one photo: try three deck styles, board "
            "materials, railing styles, board direction and deck levels, "
            "then compare the concept with the original photo."
        ),
        "sections": (
            (
                "How it works",
                "Upload a photo of your deck area, pick a style, a board "
                "material, a railing style, a board direction and a deck "
                "level, and compare the concept with the original from the "
                "same viewpoint.",
            ),
            (
                "What to verify",
                "Confirm structure, load and railing requirements with a "
                "qualified professional before building a deck.",
            ),
        ),
        "action": ("Open the deck designer", "/features/tools/deck-design"),
        "image": "tools/user-deck-dark-glass.webp",
        "alt": "Modern white flat-roof house with a dark grey deck, glass railing and grey sectional at sunset",
        "related": ("/features/tools/patio-design", "/use/ai-backyard-design", "/features/exterior-design"),
        "kind": "feature",
    },
    "/features/garden-landscape-design": {
        "title": "AI Garden & Landscape Design",
        "summary": (
            "Plan a garden and landscape from one photo: planting beds, a "
            "patio and paths together, with the house, the boundary and the "
            "route to the door staying as they are."
        ),
        "sections": (
            (
                "How it works",
                "Photograph the garden showing the beds, the patio area and "
                "the path, pick the focus and the style, and generate a "
                "concept to compare with the original photo.",
            ),
            (
                "What to verify",
                "Confirm climate, soil, drainage and mature plant sizes with "
                "a local nursery before planting.",
            ),
        ),
        "action": ("Open the garden and landscape designer", "/features/garden-landscape-design"),
        "image": "tools/user-gardenland-patio-eggchair.webp",
        "alt": "Lush garden patio with an outdoor sofa, wicker egg chair, round stone coffee table and a stepping-stone path at golden hour",
        "related": ("/features/landscaping", "/features/tools/garden-design", "/use/ai-backyard-design"),
        "kind": "feature",
    },
    "/features/tools/garden-planner": {
        "title": "AI Garden Planner",
        "summary": (
            "Plan your garden beds and paths from one photo: arrange raised "
            "or ground beds inside the visible boundary, with room to reach "
            "every plant."
        ),
        "sections": (
            (
                "How it works",
                "Photograph the garden showing the beds, the fence and the "
                "path, pick the garden type and the beds, and generate a "
                "concept to compare with the original photo.",
            ),
            (
                "What to verify",
                "Confirm climate, soil, drainage and mature plant sizes with "
                "a local nursery before planting.",
            ),
        ),
        "action": ("Open the garden planner", "/features/tools/garden-planner"),
        "image": "tools/user-gardenplan-raised-beds.webp",
        "alt": "Backyard vegetable and flower garden with three raised wooden beds, gravel paths, pink coneflowers, lavender and orange marigolds",
        "related": ("/features/landscaping", "/features/tools/garden-design", "/use/ai-backyard-design"),
        "kind": "feature",
    },
    "/features/tools/door-and-window-design": {
        "title": "AI Door and Window Design",
        "summary": (
            "Compare doors and windows on your own facade from one photo: a "
            "new front door with matching window trim, with the facade, the "
            "roofline and the openings staying as they are."
        ),
        "sections": (
            (
                "How it works",
                "Upload a photo of your house front, pick a door material "
                "and a window type, and compare the concept with the "
                "original from the same viewpoint.",
            ),
            (
                "What to verify",
                "Check the openings, the lintels and local rules before "
                "ordering doors or windows.",
            ),
        ),
        "action": ("Open the door and window designer", "/features/tools/door-and-window-design"),
        "image": "tools/user-doorwindow-colonial-diagram.webp",
        "alt": "Two-storey Colonial house front with teal annotation labels: Colonial Style, Gable Roof, Brick Veneer, Double-Hung Windows",
        "related": ("/features/exterior-design", "/features/tools/roof-design", "/features/tools/exterior-paint"),
        "kind": "feature",
    },
}

# The construction-film alias belongs to Section 3's page, but it is placed
# here (and only here) so it is not duplicated in workbench_3d.py.
# Exterior & Landscape, 25 Dec 2026: three thin auto tool pages are folded
# into their main tool pages (same tool, one page each). The alias URLs
# have no menu/footer usages, so aliasing is safe.
ALIASES_ADD = {
    "/features/tools/home-construction-film": "/features/3d-video-walkthrough",
    "/features/tools/landscape-design": "/features/landscaping",
    "/features/tools/backyard-design": "/use/ai-backyard-design",
    "/features/tools/house-exterior": "/features/exterior-design",
}

COMPARISON_ADD = {
    "/features/tools/exterior-renovator": (
        "exterior-design",
        "Two-storey house with cracked beige stucco before renovation",
        "The same house renovated with stone veneer and taupe stucco",
    ),
}

# No legacy-label corrections needed: "Exterior renovator" already resolves
# to the live /features/exterior-design, "Landscaping" and "Garden design"
# to the live /features/garden-landscape-design, and "Backyard design" to
# the live /use/ai-backyard-design.
# Parent-added (2026-12-24 integration): point the header/footer menu at
# the rebuilt workbench pages. The raw menu hrefs already name these URLs;
# LEGACY_FEATURE_LABELS used to override them to the older guide pages
# (/features/exterior-design, /features/garden-landscape-design), which
# stay live as content pages. "3D model generator" is intentionally NOT
# repointed: STUDIO_DESTINATIONS sends it to the working studio tool
# /ai-3d-model-generator, which is the right destination for that label.
MENU_FIXES = [
    ("Exterior renovator", "/features/tools/exterior-renovator"),
    ("Landscaping", "/features/landscaping"),
    ("Garden design", "/features/tools/garden-design"),
]

IMAGES_NEEDED = [
    (
        "backyard-wooden-deck.jpg",
        "https://www.pexels.com/photo/brown-wooden-patio-in-the-backyard-of-a-house-8031887/",
        "Pexels Licence",
        "/use/ai-backyard-design",
    ),
    (
        "garden-patio-seating.jpg",
        "https://www.pexels.com/photo/charming-garden-patio-with-secluded-seating-32500241/",
        "Pexels Licence",
        "/features/tools/garden-design",
    ),
]
