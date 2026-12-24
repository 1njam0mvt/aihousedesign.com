"""Workbench data — Section 2: Exterior & Landscape.

Pure data only: dicts, tuples and strings. No imports of site modules,
no side effects. Parent merges this into core/site_sections.py.

Image honesty notes (verified 2026-12-24):
- exterior-design before/after webps are the site's own TRUE same-house
  pair (cracked beige stucco house -> same house renovated with stone
  veneer and taupe stucco).
- static/img/features/preview-garden.jpg and static/img/house-dusk.webp
  show the SAME house at dusk (preview-garden.jpg is a crop of the same
  render), so they must never be paired as a before/after.
- No true before/after pair exists in the zip for landscaping, garden
  design, backyard or home addition, so those pages use slider None and
  say so in their leads.
- Two new free-licence Pexels photos were downloaded into
  static/img/tools/ (see IMAGES_NEEDED): a real backyard and a real
  planted garden patio. Both were viewed to confirm what they show.
"""

WORKBENCH = {
    "/features/tools/exterior-renovator": {
        "hero_title": "Renovate your house exterior from one photo",
        "hero_lead": (
            "Upload a photo of your house and try a new facade before anyone "
            "picks up a brush: change the style, the colours and the exterior "
            "details, then compare the concept with the original photo. Free, "
            "no login, no signup."
        ),
        "hero_image": "img/features/exterior-design-after-1200.webp",
        "hero_alt": "Renovated two-storey house exterior with stone veneer and taupe stucco",
        "badges": ["Free to try", "No signup", "Same-photo comparison"],
        "panel_title": "Redesign your exterior",
        "tabs": [("design", "Design"), ("edit", "Edit")],
        "upload": {
            "label": "Upload a photo of your house",
            "hint": "JPG, PNG or WebP. A straight-on daytime photo works best.",
        },
        "groups": [
            {
                "id": "style",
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
                "label": "Colour palette",
                "options": [
                    "Warm White", "Taupe", "Sage Green", "Terracotta",
                    "Charcoal", "Timber Brown", "Stone Grey", "Cream",
                ],
                "default": "Warm White",
            },
            {
                "id": "elements",
                "label": "Exterior elements",
                "options": [
                    "Shutters", "Canopy", "Greenery", "Wood Slats",
                    "Decorative Trim",
                ],
                "default": "Greenery",
            },
            {
                "id": "edit-action",
                "label": "Custom edit",
                "options": [
                    "Remove Objects", "Change Materials", "Add Elements",
                ],
                "default": "Change Materials",
            },
        ],
        "selects": [
            {
                "id": "scope",
                "label": "Exterior scope",
                "options": [
                    "Whole facade", "Front door and porch",
                    "Upper floor only", "Ground floor only",
                ],
            },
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
                    "Upload a photo and try a concept without an account or "
                    "a payment step.",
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
                    "img/tools/exterior-modern-house-dusk.jpg",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/tools/garden-landscaped-pavers-patio.jpg",
                    "/features/tools/garden-design",
                ),
                (
                    "AI Exterior Design",
                    "Compare facade finishes and porch details on a photo.",
                    "img/tools/exterior-old-house-renovation.jpg",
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
        "hero_title": "Design your landscape from a photo of your yard",
        "hero_lead": (
            "Plan paths, planting, patios and seating for the front yard or "
            "the back yard, and see the idea on your own plot before anything "
            "is planted or paved. Free, no login, no signup."
        ),
        "hero_image": "img/house-dusk.webp",
        "hero_alt": "Landscaped modern house with terrace lighting at dusk",
        "hero_section_image": "img/tools/garden-landscaped-pavers-patio.jpg",
        "hero_section_alt": "Landscaped garden with pavers and patio seating",
        "badges": ["Free to try", "No signup", "Front or back yard"],
        "panel_title": "Plan your landscape",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your yard",
            "hint": "JPG, PNG or WebP. Show the boundary, the house and the area to change.",
        },
        "groups": [
            {
                "id": "yard-type",
                "label": "Type",
                "options": ["Front Yard", "Back Yard"],
                "default": "Front Yard",
            },
            {
                "id": "style",
                "label": "Landscape style",
                "options": [
                    "Minimalist", "Modern", "Scandinavian", "Japanese",
                    "Geometric Beds", "French Formal", "Classic",
                    "Mediterranean", "Meadow", "English Cottage",
                    "Australian Native", "Cozy Space",
                ],
                "default": "Modern",
            },
            {
                "id": "maintenance",
                "label": "Maintenance",
                "options": ["Low maintenance", "Medium maintenance", "High maintenance"],
                "default": "Low maintenance",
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
                    "Paths", "Patio", "Planting Beds", "Lawn",
                    "Garden Lighting",
                ],
                "default": "Paths",
            },
        ],
        "selects": [
            {
                "id": "scope",
                "label": "Landscape scope",
                "options": [
                    "Whole yard", "Entrance and path",
                    "Seating area only", "Planting beds only",
                ],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Design this {yard-type} landscape in {style} style with "
            "{maintenance} upkeep and a {colour} palette, keeping the "
            "existing trees and the route from the house."
        ),
        "photo_preset": ("outdoor-design", "Landscape design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What landscaping on this page covers",
            "items": [
                (
                    "Front yard or back yard",
                    "Start from the yard you actually have — the entrance "
                    "and street view, or the private space behind the house.",
                ),
                (
                    "Twelve styles to compare",
                    "From Minimalist and Japanese to English Cottage and "
                    "Meadow, each style changes the planting, the shapes and "
                    "the mood of the same yard.",
                ),
                (
                    "Maintenance, stated up front",
                    "Choose how much upkeep you want before the planting is "
                    "planned, so the concept fits the time you have.",
                ),
            ],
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
                    "Choose front or back yard, one of the twelve styles, "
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
                    "img/tools/exterior-modern-cottage-courtyard.jpg",
                    "/features/tools/garden-design",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/tools/patio-poolside.jpg",
                    "/use/ai-backyard-design",
                ),
                (
                    "Exterior Renovator",
                    "Try a new facade style on a photo of your house.",
                    "img/tools/exterior-modern-house-facade.jpg",
                    "/features/tools/exterior-renovator",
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
        "hero_title": "Design a garden with beds, a patio and paths",
        "hero_lead": (
            "Garden design is the smaller, closer job inside landscaping: "
            "planting beds, a paved patio and the paths between them. Start "
            "from a photo of your garden and try a planting plan that fits "
            "the space you have. Free, no login, no signup. The photo below "
            "is a real planted garden with a stone patio — an example of the "
            "finished look, not a before-and-after of one garden."
        ),
        "hero_image": "img/tools/garden-patio-seating.jpg",
        "hero_alt": "Planted garden with a stone patio, table and chairs under a sun umbrella",
        "hero_section_image": "img/tools/patio-poolside.jpg",
        "hero_section_alt": "Patio with a swimming pool and garden",
        "badges": ["Free to try", "No signup", "Beds, patio and paths"],
        "panel_title": "Plan your garden",
        "tabs": None,
        "upload": {
            "label": "Upload a photo of your garden",
            "hint": "JPG, PNG or WebP. Show the beds, the patio area and the path.",
        },
        "groups": [
            {
                "id": "focus",
                "label": "Garden focus",
                "options": ["Planting Beds", "Patio", "Paths", "Whole Garden"],
                "default": "Whole Garden",
            },
            {
                "id": "style",
                "label": "Garden style",
                "options": [
                    "Cottage", "Modern", "Mediterranean", "Japanese",
                    "English Cottage", "Minimalist",
                ],
                "default": "Cottage",
            },
            {
                "id": "planting",
                "label": "Planting",
                "options": [
                    "Low maintenance", "Seasonal colour",
                    "Native plants", "Herbs and edibles",
                ],
                "default": "Low maintenance",
            },
            {
                "id": "colour",
                "label": "Colour palette",
                "options": [
                    "Green and White", "Warm Terracotta", "Flowering Colour",
                    "Cool Grey and Green",
                ],
                "default": "Green and White",
            },
        ],
        "selects": [
            {
                "id": "scope",
                "label": "Garden scope",
                "options": [
                    "Whole garden", "One bed", "Patio area only",
                    "Path and entrance",
                ],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Design this garden with a {focus} focus in {style} style, "
            "{planting} planting and a {colour} palette, keeping the "
            "visible boundary and the path to the door."
        ),
        "photo_preset": ("outdoor-design", "Garden planner"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What garden design on this page covers",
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
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscaping",
                    "Plan paths and planting for the whole front or back yard.",
                    "img/tools/garden-dense-planting-before.jpg",
                    "/features/landscaping",
                ),
                (
                    "Backyard Design",
                    "Seating, a deck and a clear route from the back door.",
                    "img/collections/assam-type-house-design.webp",
                    "/use/ai-backyard-design",
                ),
                (
                    "Home Addition",
                    "Compare a room extension or added storey on your house.",
                    "img/real-photos/luxury-villa-exterior-night.jpg",
                    "/features/home-addition",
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
        "hero_title": "Design your backyard from a photo",
        "hero_lead": (
            "Mark the trees, the drainage and the route from the back door, "
            "then try seating, a deck and planting on a photo of your own "
            "backyard. Free, no login, no signup. The photo below is a real "
            "backyard — a wooden deck with built-in benches, a lawn and a "
            "stepping-stone path — shown as an example of the kind of space "
            "this page designs."
        ),
        "hero_image": "img/tools/backyard-wooden-deck.jpg",
        "hero_alt": "Real backyard with a wooden deck, built-in benches, lawn and stepping-stone path",
        "hero_section_image": "img/tools/exterior-modern-cottage-courtyard.jpg",
        "hero_section_alt": "Modern cottage with a courtyard garden",
        "badges": ["Free to try", "No signup", "Real backyard example"],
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
                "options": [
                    "Modern", "Rustic", "Coastal", "Mediterranean",
                    "Minimalist", "Family-friendly",
                ],
                "default": "Modern",
            },
            {
                "id": "elements",
                "label": "Backyard elements",
                "options": [
                    "Deck", "Pergola", "Fire Pit", "Planting",
                    "Path Lighting",
                ],
                "default": "Deck",
            },
        ],
        "selects": [
            {
                "id": "scope",
                "label": "Backyard scope",
                "options": [
                    "Whole backyard", "Seating area only",
                    "Lawn and planting", "Route from the back door",
                ],
            },
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Design this backyard for {use} in {style} style, keeping the "
            "trees, the drainage and a clear route from the back door."
        ),
        "photo_preset": ("outdoor-design", "Backyard design"),
        "slider": None,
        "media": None,
        "capabilities": {
            "title": "What backyard design on this page covers",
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
        "explore": {
            "title": "Explore more outdoor tools",
            "cards": [
                (
                    "Landscaping",
                    "Plan paths and planting for the whole front or back yard.",
                    "img/real-photos/modern-two-storey-house-wood-facade.jpg",
                    "/features/landscaping",
                ),
                (
                    "Garden Design",
                    "Planting beds, a patio and paths for a smaller garden.",
                    "img/real-photos/modern-two-storey-loft-house-glass.jpg",
                    "/features/tools/garden-design",
                ),
                (
                    "Exterior Renovator",
                    "Try a new facade style on a photo of your house.",
                    "img/real-photos/modern-house-exterior-pool-3d-render.webp",
                    "/features/tools/exterior-renovator",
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
        "badges": ["Free to try", "No signup", "Measured brief"],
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
        "image": "house-dusk.webp",
        "alt": "Landscaped modern house with terrace lighting at dusk",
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
        "image": "tools/garden-patio-seating.jpg",
        "alt": "Planted garden with a stone patio, table and chairs under a sun umbrella",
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
        "image": "tools/backyard-wooden-deck.jpg",
        "alt": "Real backyard with a wooden deck, built-in benches, lawn and stepping-stone path",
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
}

# The construction-film alias belongs to Section 3's page, but it is placed
# here (and only here) so it is not duplicated in workbench_3d.py.
ALIASES_ADD = {
    "/features/tools/home-construction-film": "/features/3d-video-walkthrough",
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
