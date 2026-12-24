"""Content for the public Features, Solutions and Resources directories."""
from dataclasses import dataclass, replace
from urllib.parse import urlsplit, parse_qs
import re

from core.design_directory import PHOTO_TASKS, SECTIONS, SEARCH_GUIDES, photo_link
from core import seo


@dataclass(frozen=True)
class Page:
    title: str
    summary: str
    sections: tuple = ()
    action: tuple = ("Open AI House Designer", "/designer")
    image: str = "feature-ai.webp"
    alt: str = "Modern house exterior design concept"
    related: tuple = ()
    kind: str = "resource"


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower().replace("'", "")).strip("-")


PLAN = ("feature-2d.webp", "Architectural floor plan with dimensions and room labels")
HOUSE = ("house-white.webp", "Daylight exterior with timber cladding and glazed balconies")
ROOM = ("real-photos/before-after-living-room-sketch-furnished.jpg", "Living room sketch alongside a furnished design concept")
MODEL = ("builder-preview.webp", "3D house builder showing a furnished layout")
GARDEN = ("house-dusk.webp", "Landscaped modern house with terrace lighting at dusk")
PLANS = "/design-studio/#planStudio"
PHOTO = "/design-studio/#photo-studio"


def task(group, name):
    return photo_link("Open photo studio", name, group)[1].replace("&task=", "&preset=")


FEATURE_ROWS = (
    ("interior-design", "AI Interior Design", "Redesign a room from a photo while giving the studio clear instructions about which features to preserve.", task("interiors", "Interior style transfer"), ROOM, "Take a level photo from a corner. State the room type, preferred style and furniture you want to keep. Compare the result from the original angle before buying anything.", "Generated images can move fixtures or change apparent dimensions. Check every proposed change against the source photo and actual room."),
    ("exterior-design", "AI Exterior Design", "Compare facade finishes, cladding, porch details and exterior colours using a photograph of the house.", task("outdoor-design", "House exterior"), HOUSE, "Take a straight-on daytime photo. Identify windows, doors and rooflines that must stay. Compare light render with dark timber on the same facade.", "Check weather exposure, fire requirements and local planning restrictions before choosing cladding."),
    ("garden-landscape-design", "AI Garden & Landscape Design", "Plan paths, planting, patios and outdoor seating with a garden photo and a measured site sketch.", task("outdoor-design", "Landscape design"), GARDEN, "Mark existing trees and drainage. Describe the path between the house and seating area. Compare two planting palettes using the same viewpoint.", "Confirm climate, mature plant sizes and drainage conditions before specifying planting or paving."),
    ("virtual-staging", "AI Virtual Staging", "Explore furniture layouts for a vacant or dated room while keeping a clear record of its current condition.", task("visualization", "Virtual staging"), ROOM, "Photograph the empty room, measure its usable width and specify the furniture you want. Compare a sofa and chair arrangement with a smaller seating layout.", "Disclose virtual staging on listings and retain an unaltered photo. Confirm furniture dimensions in person."),
    ("declutter-empty-room", "Declutter & Empty Room", "Remove selected furniture and visual clutter from a room photo to explore how the available space could work.", task("interiors", "Furniture removal"), ROOM, "Start with a photo showing the whole item. Name what to remove and what to preserve. Compare the result with the original around the floor and wall edges.", "Missing parts of the floor or wall are reconstructed as a visual guess. Use inspection photos when condition matters."),
    ("floor-plan-to-3d", "2D Floor Plan to 3D", "Trace measured walls in the Plan Studio and inspect the same layout as an adjustable 3D preview.", "/design-studio/#studioPreview", PLAN, "Set the canvas width to a known measurement. Trace the outline and major partitions. Open the 3D preview to compare how the walls and furniture fit.", "The studio creates a projection of traced geometry. Confirm doors, stairs and vertical dimensions separately."),
    ("floor-plan-generator", "AI Floor Plan Generator", "Compare concept layouts using plot dimensions, room count, storeys and facing direction.", "/designer", PLAN, "Enter the frontage and depth, set bedrooms and storeys, then generate a layout. Compare entrances and room access before trying a second arrangement.", "Generated layouts are planning concepts. Confirm actual setbacks, structure and services with a professional."),
    ("3d-video-walkthrough", "3D Walkthrough Planning", "Watch an original six-stage construction film and plan a camera route for a design presentation.", "/#buildModel", MODEL, "Choose an entrance view, a connecting view and a destination. Label the room shown at each stop and use the same eye height when preparing your presentation.", "The site has a construction film and interactive models. Custom video generation and timed video exports are unavailable."),
    ("image-enhancement", "AI Image Enhancement", "Use the photo studio to test exposure and colour corrections, then inspect the result at full size.", task("visualization", "Photo enhancer"), ROOM, "Start with the highest quality original. Request an exposure adjustment and neutral whites, and compare window frames and material edges at full size.", "The photo workflow can alter details. Dedicated 2× and 4× upscaling and denoising controls are unavailable."),
    ("material-color-swap", "Material & Colour Swap", "Test paint and finish directions in a photo or compare plan finishes in the design studio.", task("interiors", "Interior paint"), ROOM, "Name the surface and a colour or material. Ask to preserve lighting and edges. Review the image alongside a real material sample in the same room.", "Photo changes are prompt-based. Pixel masks and exact colour matching are unavailable."),
    ("sketch-to-render", "Sketch to Render", "Interpret an architectural sketch as a concept image while retaining the sketch as a reference for geometry.", task("visualization", "Sketch to render"), HOUSE, "Scan a clean drawing, identify the viewing direction and specify materials. Compare the render against known opening and roof positions.", "The image studio returns a visual concept. Use a separate measured trace for scaled geometry."),
    ("furniture-finder-shopping", "Furniture Planning & Shopping List", "Build a shortlist from room measurements and visualize furniture placement before comparing retailer products.", task("interiors", "Furniture visualizer"), ROOM, "Record maximum width and depth, plus delivery clearances. Visualize the layout, then compare actual products against the same dimensions and budget.", "Retailer inventory, automated product matching and checkout are unavailable."),
    ("ai-house-design", "AI House Design", "Start with a plot and brief, then inspect a dimensioned floor plan, rotatable 3D model and elevation from the generated concept.", "/designer", PLAN, "Enter plot dimensions, facing and room count. Inspect the labelled plan and open its model and exterior views. Record the design ID and compare it with a revised brief.", "The plan and geometry are for early design. Photoreal photo-studio results are separate visual interpretations."),
    ("chat-edit-design", "Design Revisions by Brief", "Move a measured wall or repaint a selected object with a plain-language command in Plan Studio.", "/design-studio/#studio-editing", PLAN, "Draw or open a plan, then use the visible item number. Try move wall #1 right 60 cm or paint sofa #2 #7c8a68. Compare the edited drawing and use Undo command to restore it.", "In Plan Studio, plain-language move and paint commands change the selected item in place and preserve other geometry. Undo restores the previous drawing. Commands currently cover those operations."),
    ("layout-self-audit", "Layout Review & Clearance Checks", "Check measured door swings, furniture overlaps and object clearance in the Plan Studio drawing.", "/design-studio/#studio-editing", PLAN, "Place a door by clicking its hinge first and then its closed position. Draw the furniture footprints, set your clearance target and run Check layout. Review the outlined objects and read the findings.", "The checker outlines door swings that intersect furniture and furniture pairs that overlap or fall below your spacing target. It does not model a full travel route or certify building-code compliance."),
    ("photoreal-render", "Photoreal Concept Rendering", "Browse architectural reference renders or turn a sketch and material brief into a concept image.", task("visualization", "Sketch to render"), HOUSE, "Choose a view and time of day, identify the materials and compare the image against the original sketch. Keep the source drawing alongside the render when sharing.", "8K and model-linked render exports are unavailable. Image resolution and provider availability can vary."),
    ("moodboard", "Design Moodboard Guide", "Collect a room image, finish samples and short notes into a board that explains the choices behind a design.", "/gallery#design-references", ROOM, "Pick a hero room image, one main material and two accent colours. Annotate each reference with the role it serves and the product dimensions that matter.", "A dedicated moodboard canvas and shared board export are unavailable."),
    ("custom-texture-material", "Custom Texture & Material Guide", "Explore material directions and prepare repeat, scale and lighting notes before applying a textured finish.", "/builder", HOUSE, "Start with a real swatch and note its repeat length. Inspect it from close up and across the room. Compare an alternative finish before committing to a product.", "The builder offers existing finish options. Custom texture upload and procedural seamless texture generation are unavailable."),
    ("project-space-collaboration", "Project Sharing Workflow", "Share a Plan Studio drawing with a viewer link and a separate private editor link.", "/design-studio/#studio-editing", MODEL, "Create a shared project after drawing a layout. Send the viewer link for review and share the editor link only with collaborators who should be able to save revisions. If a newer revision exists, save your own copy before reopening the shared drawing.", "Shared drawings exclude reference photos. Link holders can view or edit according to their link. Earlier saved versions can be opened as separate copies. Account invitations and comments are unavailable."),
    ("quantity-takeoff-shopping-list", "Quantity Takeoff Guide", "Prepare a measured list for flooring and paint, pair each quantity with a unit and compare supplier quotes.", PLANS, PLAN, "Estimate flooring from net room area. For example, a 4 m × 3 m room starts with 12 m² before confirming cuts and supplier allowance. Record opening deductions separately for paint.", "Get supplier coverage and a measured site survey before ordering. Automated takeoff and CSV export are unavailable."),
    ("room-scan-to-plan", "Room Reference to Floor Plan", "Use a floor-plan image as a reference, trace walls at a known scale and inspect the layout in 3D.", PLANS, PLAN, "Measure a reference wall, add the plan image, set the drawing width and trace the straight walls. Use the line detection tool on clean horizontal and vertical ink lines.", "Phone LiDAR scanning, recognition of all doors and windows, and PDF scan ingestion are unavailable."),
    ("room-planner", "3D Room Planner", "Arrange furniture inside a model and compare room access as you refine the layout.", "/builder", MODEL, "Choose a base plan and place the largest furniture first. Check door routes and adjust before adding smaller accessories.", "Measure furniture and opening sizes on site before ordering."),
    ("floor-plan-editor", "Floor Plan Editor", "Draw walls and furniture at a measured scale, reopen a saved drawing, and export a plan.", PLANS, PLAN, "Set the canvas width, choose walls and trace a measured layout. Save the project file so you can open it again for revisions.", "Confirm scale after importing an export into another application."),
    ("sketch-to-floor-plan", "Sketch to Floor Plan", "Convert a measured sketch into editable lines using a trace of the original plan.", PLANS, PLAN, "Mark a measured wall, photograph the sketch straight-on and trace it in the studio. Check units and close gaps between adjacent walls.", "Automatic line detection works best on clear straight ink lines. Review the trace manually."),
    ("image-to-cad", "Image to CAD", "Trace a reference image and export measured drawing lines to DXF or DWG from the Plan Studio.", PLANS, PLAN, "Set the scale from a measured wall, trace structural lines and export DXF or DWG. Open the export in your CAD viewer and check that measurement again.", "The export contains traced lines. Drawing sets, material specifications and engineering details require additional work."),
)

PAGES = {}
for slug, title, summary, href, visual, workflow, limits in FEATURE_ROWS:
    PAGES["/features/" + slug] = Page(
        title, summary, (("How it works", workflow), ("What to verify", limits)),
        ("Open the workflow", href), *visual,
        related=("/features/floor-plan-generator", "/features/room-planner", "/solutions/homeowners"),
        kind="feature",
    )

SOLUTION_ROWS = (
    ("homeowners", "Homeowners", "Compare a remodel in your own room before committing to furniture and finishes.", "Measure the main openings, photograph the room and choose one decision to test. Compare two finish directions from the same camera position. Bring the original photo and chosen concept to the contractor.", "interior-design"),
    ("interior-designers", "Interior Designers", "Prepare two design directions clients can compare against the same brief.", "Agree on what stays, collect room dimensions and photograph the space. Label revisions by date and explain the trade-offs between palettes in the client presentation.", "moodboard"),
    ("architects", "Architects", "Explore early layout alternatives and document the questions that need technical review.", "Set plot dimensions and access first, then compare circulation and programme fit. Save the 2D study and trace measured lines for a CAD handoff. Keep the concept and verified drawing sets distinct.", "image-to-cad"),
    ("real-estate-agents", "Real Estate Agents", "Show how a vacant listing could be furnished and give buyers context about room scale.", "Keep the original photo, create one staging concept and label it as virtual staging. Add actual room dimensions and a list of any furnishings depicted for illustration only.", "virtual-staging"),
    ("home-builders-renovators", "Home Builders & Renovators", "Turn a client conversation into a visual brief and an initial scope of work.", "Separate work on the structure from finishes, fixtures and furnishings. Save a plan and elevation, record budget exclusions and get updated quotes after measuring the site.", "quantity-takeoff-shopping-list"),
    ("landscapers", "Landscapers", "Compare outdoor layouts while preserving trees, drainage paths and practical access.", "Mark the boundary, grade changes and sunny areas. Compare a larger patio with a smaller seating layout. Give clients a view plus notes about ground conditions and planting maintenance.", "garden-landscape-design"),
    ("design-enthusiasts", "Design Enthusiasts & Students", "Use one design brief to practice explaining layout, lighting and material decisions.", "Choose a room and keep the footprint fixed. Make two versions with different circulation or daylight priorities and annotate the improvement in each.", "moodboard"),
    ("furniture-retailers", "Furniture Retailers & Stagers", "Show how real product dimensions affect a customer's room layout.", "Get the room and doorway dimensions, then place furniture of similar size. Give the customer a concept view and a list of actual product widths and depths.", "furniture-finder-shopping"),
    ("self-builders", "Self-Builders", "Organize site measurements, concept drawings and cost questions before commissioning a build.", "Record site frontage and orientation, then compare two layouts. Review access and dimensions with a designer, and separate finish allowances from structural costs.", "ai-house-design"),
    ("property-developers", "Property Developers", "Compare early house or unit concepts and communicate the assumptions behind each option.", "Use one site brief to test two layouts. Record net area, entrances and the scope of each concept. Prepare annotated plans for review before planning a sales presentation.", "floor-plan-generator"),
    ("renters", "Renters", "Improve a room with movable furnishings, lighting and reversible decor.", "Photograph the room and list lease restrictions. Try a layout with freestanding storage, lamps and a rug. Check wall fixings and get approval for permanent changes.", "room-planner"),
)
for slug, title, summary, workflow, feature in SOLUTION_ROWS:
    feature_path = "/features/" + feature
    target = PAGES[feature_path]
    PAGES["/solutions/" + slug] = Page(
        title, summary, (("Project workflow", workflow),
                         ("What to bring to a review", "Bring the original measurements or photo, the chosen concept and a short list of decisions still open. " + target.sections[-1][1])),
        target.action, target.image, target.alt, (feature_path, "/resources/floor-plan-examples"), "solution",
    )

ROOM_ROWS = (
    ("kitchen", "Kitchen", "Keep the sink and range fixed. Check counter space between the sink and cooking area, then sketch appliance doors open across the main aisle."),
    ("bathroom", "Bathroom", "Keep the pipe locations visible on the plan. Compare the door swing with the basin and check how you step out of the shower."),
    ("bedroom", "Bedroom", "Set the bed size and check how a wardrobe door opens. Try wall lights if bedside tables leave too little walking space."),
    ("living-room", "Living Room", "Position seating for conversation first. Check the passage between the door and adjoining rooms before placing a side table or media unit."),
    ("closet", "Closet", "Separate short hanging, long hanging and shelves. Measure the deepest item and keep the drawer travel clear of the entrance."),
    ("office", "Home Office", "Place the screen to limit glare from the window. Measure chair travel and leave room to reach outlets and storage."),
    ("backyard", "Backyard", "Mark trees, drainage and the route from the back door. Place seating out of the main path and note where shade moves during the day."),
    ("balcony", "Balcony", "Keep a clear route to the door. Use movable planters suited to the sunlight and confirm load and railing requirements before installing anything heavy."),
    ("pooja-room", "Pooja Room", "Choose a quiet position with space to sit, store supplies and reach the shelves. Allow ventilation and follow fire-safe placement for lamps."),
    ("kids-room", "Kids’ Room", "Reserve an unobstructed play area. Set storage at a reachable height and confirm that tall furniture can be securely installed."),
)
for slug, room, guidance in ROOM_ROWS:
    related = ("/features/interior-design", "/features/room-planner", "/resources/style-library")
    path = "/resources/room-ideas/" + slug
    PAGES[path] = Page(room + " Design Ideas", guidance, (("Try two arrangements", "Draw the existing openings and mark one known dimension. Move one item at a time, then compare the walking routes before choosing a palette."),), ("Open room planner", "/builder"), *ROOM, related)
    if slug in {"kitchen", "bathroom", "bedroom", "living-room", "closet", "office", "backyard"}:
        if slug == "backyard":
            photo = task("outdoor-design", "Backyard design")
        elif slug == "closet":
            photo = task("interiors", "Interior style transfer")
        else:
            room_name = "Office" if slug == "office" else room.capitalize()
            photo = task("interiors", room_name + " design")
        PAGES["/use/ai-" + slug + "-design"] = Page("AI " + ("Office" if slug == "office" else room) + " Design", guidance,
            (("Prepare the reference", "Take a level photo and record the length of one wall. Identify finishes, fittings and openings to keep."),
             ("Compare the concept", guidance),
             ("Plan the next step", "Use a measured layout for purchases and keep the image as a reference for lighting, colour and materials.")),
            ("Open photo studio", photo), *ROOM, (path, *related[:2]), "feature")

STYLE_ROWS = (
    ("modern", "Modern", "Use clear lines, a quiet palette and deliberate contrast between glazed openings and solid walls."),
    ("minimalist", "Minimalist", "Reduce visual clutter with built-in storage and limit the finish palette to two or three materials."),
    ("scandinavian", "Scandinavian", "Balance pale timber with warm textiles and use soft task lighting where daylight falls short."),
    ("japandi", "Japandi", "Pair simple low furniture with natural wood, linen and a restrained colour palette."),
    ("boho", "Boho", "Use a neutral base and build texture with woven pieces, layered rugs and varied ceramics."),
    ("coastal", "Coastal", "Choose light tones, unfussy textiles and finishes suitable for humid conditions where applicable."),
    ("industrial", "Industrial", "Balance exposed metal and masonry with warm lighting and soft seating."),
    ("traditional", "Traditional", "Use symmetry, detailed joinery and a repeated furniture finish to give a room a coherent rhythm."),
)
for slug, style, guidance in STYLE_ROWS:
    PAGES["/resources/style-library/" + slug] = Page(style + " Interior Style", guidance,
        (("Build the palette", "Choose a floor, a wall finish and a textile. Compare the swatches together at the same time of day."),
         ("Test the style in your room", "Keep the same camera angle while changing colour and furnishings so you can see which decisions matter.")),
        ("Try the photo studio", PHOTO), *ROOM, ("/features/moodboard", "/resources/room-ideas"))

RESOURCE_ROWS = (
    ("guides", "Guides & Tutorials", "Follow measured planning, photo design and export workflows from a first brief to a shareable result.", "user-guide"),
    ("blog", "House Design Blog", "Read practical design notes about small homes, layouts, lighting and renovation decisions.", "projects"),
    ("style-library", "Interior Style Library", "Compare materials and lighting across modern, Japandi, coastal and other interior styles.", "interiors"),
    ("room-ideas", "Room Design Ideas", "Plan a room around the things people do there, then compare furniture, finishes and layouts.", "interiors"),
    ("comparisons", "Design Software Comparisons", "Compare software by the output you need, including an editable plan, a visual concept or a presentation.", "ai-design-tool-comparison"),
    ("case-studies", "Worked Design Examples", "Follow example briefs for room planning, house design and presentations. Examples illustrate workflows.", "projects"),
    ("faq", "Design Help Centre", "Find answers about free access, uploading images, exporting plans and interpreting design results.", "access"),
    ("prompt-library", "House Design Prompt Library", "Use prompts that state measurements, materials and what must stay fixed before generating a concept.", "user-guide"),
    ("cost-calculators", "Cost Guides & Calculators", "Estimate construction scope, separate allowances and compare an initial budget with local quotes.", "access"),
    ("api-docs", "API & Integrations", "Find the public catalogue statistics endpoint and understand the limits of its data.", "teams"),
    ("glossary", "House Design Glossary", "Learn the meaning of elevation, built area, facing and other terms used in house planning.", None),
    ("community-gallery", "Community Gallery", "Browse design references and see the available challenge and gallery workflows.", "challenges"),
    ("floor-plan-examples", "Floor Plan Examples", "Study plot dimensions, room access and exterior views in concept designs from the house plan gallery.", "floor-plans"),
    ("dimension-clearance-guides", "Dimension & Clearance Guides", "Review door swings, room circulation and furniture clearances using a measured plan before ordering materials.", "floor-plans"),
    ("roof-elevation-guides", "Roof & Elevation Guides", "Compare roof form, openings and façade materials against the plan and climate.", "outdoor-design"),
    ("templates", "House Design Project Templates", "Use an example design as a brief for your own plot, orientation, room list and budget.", "projects"),
)

RESOURCE_ADDITIONS = {
    "case-studies": (("Example brief: narrower house", "Keep the existing road frontage and compare a three-bedroom plan with a two-bedroom plan that has a separate work room. Check how many exterior walls get daylight and record the trade-off before moving on to finishes."),),
    "prompt-library": (
        ("House concept", "30 × 40 ft north-facing plot. Three bedrooms, a shaded entry and an open living area. Keep the stair beside the entrance."),
        ("Photo makeover", "Use a warm timber and linen palette. Keep the existing wall openings and the location of all fixed cabinetry."),
        ("Exterior", "Keep the roof and opening positions. Compare pale stucco and timber cladding on the same front elevation."),
    ),
    "api-docs": (("Public read-only example", "Send GET /api/stats to retrieve aggregate design catalogue counts. This is a public site endpoint. API keys, service guarantees, webhooks and white-label integration are unavailable."),),
    "glossary": (
        ("Elevation", "A straight-on view of one face of a building. Use it to check the relationship between openings, wall heights and the roofline."),
        ("Facing", "The orientation of the entrance or road frontage in the design brief. Confirm which definition a plan uses before comparing designs."),
        ("Built area", "An estimate of the floor area included in the concept. Methods vary locally, so compare the assumptions behind quoted area."),
        ("Virtual staging", "A visual concept that adds furnishings to a room image. Keep the original and disclose the edit where it is published."),
        ("Japandi and biophilic design", "Japandi combines restrained forms and natural materials. Biophilic design brings elements such as daylight, planting and natural textures into a space."),
    ),
    "dimension-clearance-guides": (("Measure the space someone actually uses", "Measure clear openings inside doorframes and sketch furniture in its open state. Check stair headroom and landing depth in section. Accessibility, egress and stair requirements depend on local rules and project type."),),
    "roof-elevation-guides": (("Gable, hipped and flat roofs", "A gable roof has two principal slopes. A hipped roof slopes on all sides. A low-slope roof needs a designed drainage route and waterproofing. Compare shadows, eaves and heights on front and side elevations."),
                              ("Budget the full assembly", "Ask for separate quantities for roof covering, framing, insulation, drainage and access. Compare quotations on the same scope.")),
    "cost-calculators": (("From estimate to budget", "Use built area and finish level as a first approximation. List separately any site preparation, permits, professional fees, furniture and contingencies. Confirm pricing with itemized local quotes."),),
}

RESOURCE_ACTIONS = {
    "api-docs": ("View catalogue statistics JSON", "/api/stats"),
    "cost-calculators": ("Open construction cost estimator", "/#cost-estimator"),
    "community-gallery": ("Browse the 3D renders gallery", "/gallery/3d-renders"),
    "floor-plan-examples": ("Browse house plans", "/gallery"),
    "faq": ("Open full FAQ", "/faq"),
    "templates": ("Browse starter layouts", "/builder"),
    "prompt-library": ("Read prompt examples", "/guides/prompts-for-ai-house-design/"),
}

for slug, title, summary, legacy in RESOURCE_ROWS:
    source = SECTIONS.get(legacy)
    body = RESOURCE_ADDITIONS.get(slug, ()) + (source.topics if source else ())
    if legacy in SEARCH_GUIDES:
        body += SEARCH_GUIDES[legacy]
    PAGES["/resources/" + slug] = Page(title, summary, body,
        RESOURCE_ACTIONS.get(slug, ("Open the catalogue", "/gallery")),
        *(PLAN if slug in {"floor-plan-examples", "dimension-clearance-guides", "templates"} else HOUSE),
        related=("/features/ai-house-design", "/solutions/homeowners"))

COMPARISON_ROWS = (
    ("aihouse", "AiHouse", "AiHouse describes an editable 3D workflow for design and manufacturing. Compare cabinet outputs, purchasing and manufacturing integration if those are project requirements.", "https://www.aihouse.com/global"),
    ("homedesignsai", "HomeDesignsAI", "HomeDesignsAI presents a photo-redesign workflow for interiors, exteriors and gardens. Test a single facade photo and check whether the openings you want to keep survive the edit.", "https://homedesigns.ai/"),
    ("archiagent", "Archiagent", "Archiagent describes metric, walkable building concepts from a prompt. Use a two-storey brief to compare how each tool shows stairs, aligned floors and editable dimensions.", "https://www.archiagent.ai/ai-house-design"),
    ("planner-5d", "Planner 5D", "Planner 5D distinguishes visual AI concepts from editable 2D and 3D projects. Run the same room brief through both kinds of workflow before deciding which output you need.", "https://planner5d.com/use/ai-interior-design"),
)
for slug, label, summary, url in COMPARISON_ROWS:
    PAGES["/resources/comparisons/vs-" + slug] = Page("AI House Design vs " + label, summary, (
        ("Use the same brief", "Use one measured plan and specify the same rooms and fixed features. Check scale, output format, ownership terms and whether later revisions preserve earlier decisions."),
        ("Public source", "Product documentation reviewed on 12 December 2026. Capabilities described by the provider should be checked in your workflow before you assemble a project around them."),
    ), ("Open " + label + " product page", url), *HOUSE, ("/resources/comparisons", "/pricing"))

BLOG_ROWS = (
    ("plan-a-small-apartment", "Plan a Small Apartment", "Mark door travel in each room before placing furniture. A smaller sofa and movable table can keep the same space useful for guests and daily meals."),
    ("check-kitchen-island-clearances", "Check Kitchen Island Clearances", "Draw the fridge, drawers and dishwasher open on the plan. If two doors block the only route, shorten the island or use a peninsula."),
    ("choose-a-room-colour-palette", "Choose a Room Colour Palette", "Compare paint at the window and in the far corner. Photograph the same swatches in daylight and evening light before buying a full batch."),
    ("budget-a-first-remodel", "Budget a First Remodel", "List work by room and identify hidden work such as wiring and plumbing. Ask each contractor to price the same tasks and record exclusions."),
    ("measure-before-buying-a-sofa", "Measure Before Buying a Sofa", "Measure the stair turn, lift and front door as well as the room. Confirm whether legs detach and whether the carton can travel through each opening."),
    ("plan-a-shaded-porch", "Plan a Shaded Front Porch", "Note when direct sun reaches the entrance. Compare a longer roof overhang with a screen that shades the door while preserving a view out."),
    ("lay-out-a-two-storey-house", "Lay Out a Two-Storey House", "Place the stair and main services on both floors before refining individual rooms. Check where the upper landing arrives and whether it gives private access to bedrooms."),
    ("refresh-a-rental-living-room", "Refresh a Rental Living Room", "Use freestanding storage and lamps to change the room without new fixings. Save the original layout and check the lease before hanging heavy pieces."),
    ("plan-outdoor-seating", "Plan Outdoor Seating", "Mark wind exposure and shade at the times you plan to sit outside. Keep the route to the house passable when every chair is pulled out."),
    ("choose-a-roof-for-your-concept", "Choose a Roof for Your Concept", "Compare gable, hipped and low-slope assemblies against the same plan. Review drainage, headroom and the elevations before choosing one."),
    ("prepare-a-photo-for-ai-editing", "Prepare a Photo for AI Editing", "Hold the camera level and capture enough of the room to show the fixed openings. List what stays before describing the change you want."),
    ("share-a-floor-plan-for-review", "Share a Floor Plan for Review", "Use a scale reference, label assumptions and date each export. Give reviewers one measurable question so their feedback helps the next decision."),
)
for slug, title, summary in BLOG_ROWS:
    PAGES["/resources/blog/" + slug] = Page(title, summary, (
        ("Record the constraint", "In your first version, highlight the dimensions or fixed features the design depends on. Keep that reference when you revise the layout."),
        ("Compare a second option", "Change one thing, then look for its effect on access, cost and daily use. Share the original and revised versions with the person who will use the space."),
    ), ("Explore design ideas", "/gallery"), *HOUSE, ("/resources/blog", "/resources/guides"), "article")

for slug, legacy in (("exterior-landscape", "outdoor-design"), ("visualization", "visualization"), ("video-planning", "visualization"), ("languages", "design-by-language")):
    source = SECTIONS[legacy]
    title = "Video Planning Guide" if slug == "video-planning" else source.title
    PAGES["/resources/guides/" + slug] = Page(title, source.intro, source.topics,
        source.links[0], *HOUSE, ("/resources/guides", "/features/ai-house-design"))

GUIDE_PATHS = {"/resources/guides/" + p["path"].strip("/").split("/")[-1]: key
               for key, p in seo.ALL_PAGES.items()}

PHOTO_ROUTES = {}
for group, entries in PHOTO_TASKS.items():
    for label, (mode, prompt) in entries.items():
        path = "/features/tools/" + slugify(label)
        PHOTO_ROUTES[(group, label)] = path
        PAGES[path] = Page(label, prompt, (
            ("Prepare the input", "Describe the result and list the surfaces, openings and other fixed features to preserve. Use your own reference photo if the workflow requires one."),
            ("Check the concept", "Compare the result with the source at the same view. Verify material edges, proportions and actual dimensions before making project decisions."),
        ), ("Open this preset in the photo studio", task(group, label)),
            *(HOUSE if group == "outdoor-design" else ROOM), ("/features/interior-design", "/resources/prompt-library"), "feature")

PAGES["/pricing"] = Page("AI House Design Pricing", "Browse plans, generate house layouts and use the 3D builder for free without an account.", (
    ("Free browser tools", "Browse the catalogue, generate a concept, and explore the 3D builder. You can export a drawing from the Plan Studio."),
    ("Photo studio availability", "Photo tools depend on available model service capacity. The site does not publish paid tiers or sell photo credits."),
    ("Construction budget", "A construction cost estimate covers a separate project expense. Confirm local prices and professional fees before relying on an estimate."),
), related=("/features", "/resources/cost-calculators"))

PAGES["/about"] = Page("About AI House Design", "Explore home ideas with floor plans, rotatable 3D models, elevation views and early construction estimates.", (
    ("How designs are prepared", "The designer uses plot and room inputs to build a layout concept. The builder and studio provide ways to explore alternatives and communicate a brief."),
    ("Review before building", "Use the ideas for early planning. A qualified professional should verify dimensions, regulations and building requirements."),
), related=("/methodology", "/contact"))

for path in ("/login", "/signup", "/app"):
    PAGES[path] = Page("Start Designing" if path == "/app" else "Design Without an Account",
        "Open the designer directly. The public design tools are available without a username or password.",
        (("Save your work", "Bookmark a catalogue design or export the project and label the version so you can find it again."),),
        related=("/pricing", "/builder"))

HUBS = {
    "/features": ("House Design Features", "Find the right workflow for a house plan, room makeover, exterior study or design presentation."),
    "/solutions": ("House Design Solutions", "Explore workflows by project role, from a room refresh to a measured brief for an architect."),
    "/resources": ("House Design Resources", "Browse guides, examples, terminology and comparison articles for your next design decision."),
}

ALIASES = {
    "/use/ai-interior-design": "/features/interior-design",
    "/use/ai-house-design": "/features/ai-house-design",
    "/features/tools/furniture-design": "/features/tools/furniture-generator",
    "/resources/room-ideas/home-office": "/resources/room-ideas/office",
    "/resources/comparisons/vs-planner5d": "/resources/comparisons/vs-planner-5d",
}

PUBLIC_PATHS = tuple(path for path in (*HUBS, *PAGES, *GUIDE_PATHS) if path not in {"/login", "/signup", "/app"})

FAQ_ITEMS = (
    ("Can I use this without an account?", "The public designer, gallery and builder can be opened without an account."),
    ("How long does a design take?", "Start with the brief and reference measurements. Processing time depends on the tool, project and service availability."),
    ("What does it cost?", "The public planning tools are free. Photo processing is subject to service availability."),
    ("Can I use the result on a real project?", "Use it as a concept or brief. Have dimensions, structure and local requirements verified before construction."),
    ("Which photos can I upload?", "Use photos you have permission to edit. Follow the Privacy Policy for information about photo processing."),
    ("Can I share a concept?", "Share a public design link or permitted export. Check image rights and label virtually staged listing images."),
)

FEATURE_NAV = (
    ("Interiors & furniture", ("interior-design", "virtual-staging", "declutter-empty-room", "room-planner", "moodboard", "furniture-finder-shopping")),
    ("Exteriors & landscape", ("exterior-design", "garden-landscape-design", "material-color-swap", "custom-texture-material")),
    ("Floor plans & CAD", ("ai-house-design", "floor-plan-generator", "floor-plan-editor", "floor-plan-to-3d", "sketch-to-floor-plan", "image-to-cad", "room-scan-to-plan", "layout-self-audit")),
    ("Renders & projects", ("photoreal-render", "sketch-to-render", "image-enhancement", "3d-video-walkthrough", "chat-edit-design", "project-space-collaboration", "quantity-takeoff-shopping-list")),
)

LEGACY_RESOURCES = {
    "floor-plans": "/resources/floor-plan-examples",
    "interiors": "/resources/room-ideas",
    "outdoor-design": "/resources/guides/exterior-landscape",
    "visualization": "/resources/guides/visualization",
    "projects": "/resources/case-studies",
    "teams": "/solutions/design-enthusiasts",
    "challenges": "/resources/community-gallery",
    "access": "/pricing",
    "solutions": "/solutions",
    "comparisons": "/resources/comparisons",
    "enhancement": "/features/image-enhancement",
    "user-guide": "/resources/guides",
    "design-by-language": "/resources/guides/languages",
    "ai-design-tool-comparison": "/resources/comparisons",
}


def directory_items(path):
    if path == "/features":
        return [(key, page.title, page.summary) for key, page in PAGES.items() if page.kind == "feature"]
    if path == "/resources/guides":
        extra = [(key, seo.ALL_PAGES[value]["nav"], seo.ALL_PAGES[value]["desc"]) for key, value in GUIDE_PATHS.items()]
    else:
        extra = []
    prefix = path.rstrip("/") + "/"
    return [(key, page.title, page.summary) for key, page in PAGES.items()
            if key.startswith(prefix) and "/" not in key[len(prefix):]] + extra


LEGACY_FEATURE_LABELS = {
    "Interior remodel": "/features/interior-design",
    "AI room design": "/features/tools/room-design-concept",
    "Room planner": "/features/room-planner",
    "Kitchen design": "/use/ai-kitchen-design",
    "Bathroom design": "/use/ai-bathroom-design",
    "Bedroom design": "/use/ai-bedroom-design",
    "Home decor ideas": "/features/tools/home-decor-ideas",
    "Exterior renovator": "/features/exterior-design",
    "Landscaping": "/features/garden-landscape-design",
    "Garden design": "/features/garden-landscape-design",
    "Backyard design": "/use/ai-backyard-design",
    "Floor plan creator": "/features/floor-plan-generator",
    "Floor plan editor": "/features/floor-plan-editor",
    "AI floor plan generator": "/features/floor-plan-generator",
    "House plan generator": "/features/ai-house-design",
    "Plan visualizer": "/features/floor-plan-to-3d",
    "Floor plan to 3D": "/features/floor-plan-to-3d",
    "3D room planner": "/features/room-planner",
    "Sketch to floor plan": "/features/sketch-to-floor-plan",
    "Image to CAD": "/features/image-to-cad",
    "Floor plan guide": "/resources/floor-plan-examples",
    "Floor plan gallery": "/resources/floor-plan-examples",
    "Virtual staging": "/features/virtual-staging",
    "Furniture try-on": "/features/furniture-finder-shopping",
    "Furniture removal": "/features/declutter-empty-room",
    "Sketch to render": "/features/sketch-to-render",
    "Paint color visualizer": "/features/material-color-swap",
    "3D model generator": "/features/ai-house-design",
    "3D renders gallery": "/resources/community-gallery",
    "Home construction film": "/features/3d-video-walkthrough",
    "Video planning guide": "/resources/guides/video-planning",
    "Image upscaling guide": "/features/image-enhancement",
    "Photo enhancer": "/features/image-enhancement",
    "Object removal": "/features/declutter-empty-room",
}


STUDIO_DESTINATIONS = {
    "Floor plan generator": "/floor-plan-generator",
    "AI floor plan generator": "/floor-plan-generator",
    "3D model generator": "/ai-3d-model-generator",
    "Home addition": "/home-addition-visualizer",
    # "Furniture design" is deliberately NOT here any more (24 Dec 2026):
    # the label used to point at the studio page /ai-furniture-generator,
    # but the Features workbench page /features/tools/furniture-generator
    # is now the proper section, so the menu falls through to
    # PHOTO_ROUTES and links there instead — same as "Furniture
    # replacement". The studio page itself is untouched and still
    # reachable from /ai-studio and its direct URL (and from the
    # workbench page's "Open the studio" button).
    "Room photo to video": "/image-to-video",
    "Image to DXF / DWG": "/image-to-dxf",
}


def feature_destination(label, href):
    if label in STUDIO_DESTINATIONS:
        return STUDIO_DESTINATIONS[label]
    if label in LEGACY_FEATURE_LABELS:
        return LEGACY_FEATURE_LABELS[label]
    query = parse_qs(urlsplit(href).query)
    return PHOTO_ROUTES.get((query.get("group", [None])[0], query.get("task", [None])[0]), href)


COMPARISON_IMAGES = {
    "/features/exterior-design": ("exterior-design", "Street view of a two-storey house before facade renovation",
                                  "Exterior concept with light plaster and timber facade accents"),
    "/features/image-enhancement": ("image-enhancement", "An interior reference with subdued exposure",
                                     "An AI-generated example of brighter exposure and more neutral colour"),
    "/features/interior-design": ("interior-design", "Unfurnished living room with oak floor and a white wall",
                                  "Japandi living room concept with sage sofa and oak furniture"),
    "/features/virtual-staging": ("interior-design", "Unfurnished living room with an oak floor",
                                 "Virtually staged living room with a sofa, table and rug"),
}

SOCIAL_IMAGE_KEYS = {
    HOUSE[0]: "house", PLAN[0]: "plan", ROOM[0]: "room", MODEL[0]: "model", GARDEN[0]: "garden",
}

INTERIOR_PAGE = "/features/interior-design"
interior_page = PAGES[INTERIOR_PAGE]
PAGES[INTERIOR_PAGE] = replace(interior_page, sections=(*interior_page.sections,
    ("Measure before you redesign", "Write down the usable width and depth, ceiling height, each door opening, and the locations of radiators, outlets and fixed joinery. Measure to the inside faces of the walls and check for projecting trim. If a room is irregular, draw it as two rectangles and note what joins them. Record the position of a window from the nearest corner so that the same measurements can be used to place furniture in Plan Studio. Save the photo and measured sketch as separate files. The image helps compare visual ideas, while the drawing helps you judge whether items fit."),
    ("A worked living room brief", "Consider a 4.2 m by 3.4 m living room, which has 14.28 m? of floor area before accounting for any built-ins. Compare a 2.1 m sofa and a 1.8 m sofa against the same wall. The shorter sofa leaves 30 cm more wall length for a side table or circulation. Make a second plan with the chair pulled out and the entry door open. If people cannot get from the door to the adjoining space easily, move the table or choose shallower furniture before changing the room's palette. Include the package size when checking access through the hallway or stairs."),
    ("Six decisions to test", "Compare sofa depth and orientation before choosing upholstery. Use lighting to separate reading from television viewing. Compare a wall colour in daylight and under the lamps you use at night. Try a rug that links seating without extending into the door swing. Choose a window treatment that clears the radiator or air-conditioning unit. Decide where everyday items will be stored so the surfaces shown in the concept can stay clear in use. Change one variable per version so you can explain why an option worked better."),
    ("Choose a style around the room's light", "Japandi and Scandinavian palettes use timber and quiet textiles, but a pale wood finish can look very different beside a north-facing window and in an evening photo. A dark wall can frame a media unit, provided you check reflections on the screen and contrast for the people who use the space. If a room already has a strong material such as patterned tile or exposed brick, start the palette with that material. Compare shortlisted finishes by placing the samples beside one another in the room. The colours on screen describe a direction and may not match a product swatch."),
    ("Copy-ready prompts", "For a living room, try: Keep the existing window and doorway. Add a low oak coffee table, sage sofa and linen curtain. For a bedroom, try: Keep the wardrobe and bed position. Compare a warm wall finish and lamps with enough clearance beside the bed. For a compact dining room, try: Keep the walkway between the two doors. Show a four-seat table with a slim storage unit. If the result changes the room shell, re-state the fixed features and compare the result against the original viewpoint."),
    ("Prepare a project review", "Keep three items for review: the original photo or sketch, one concept image showing your preferred change, and a drawing with dimensions or a list of measurements. Add an explicit decision such as whether to keep the existing sofa or move the table. If you share the drawing with a partner, use the viewer link for feedback and reserve the editor link for the person making changes. Ask a contractor or qualified professional to confirm services and structural changes. When a concept is used for a listing, retain the original and clearly disclose virtual staging. Photo processing is subject to service availability."),
))

SOLUTION_DESTINATIONS = {
    "interior-designers": "/solutions/interior-designers",
    "homeowners": "/solutions/homeowners",
    "real-estate": "/solutions/real-estate-agents",
    "architects": "/solutions/architects",
    "students": "/solutions/design-enthusiasts",
    "design-enthusiasts": "/solutions/design-enthusiasts",
}

# The same reference is available from the original interior resources and the feature page.
INTERIOR_REFERENCES = (
    ("2d-floor-plan-3d-interior-split-view.jpg", "Floor plan above a furnished three-dimensional interior view",
     "Start with the plan to identify fixed openings. Use the rendered view to compare how the furniture relates to circulation."),
    ("isometric-3d-interior-kitchen-living-room.jpg", "Isometric kitchen and living room with a seating area",
     "Check the routes between the kitchen and seating. Compare the furniture footprints before choosing a larger table or sofa."),
    ("before-after-living-room-sketch-furnished.jpg", "Living room sketch alongside a furnished interior concept",
     "Keep the sketch with the concept. Compare the window position and main furniture layout before treating the image as a brief."),
)

PHOTO_REVIEW = {
    "generate": ("Describe the room or object, include a measured width if available, and name two materials you want to compare.",
                 "Check whether doorways, furniture and apparent scale make sense. Use the image as a visual reference and confirm any purchase against real measurements."),
    "redesign": ("Choose a level photo that shows the openings and fixed items you want to preserve. Add those details to the preset before submitting.",
                 "Compare the result with your original photo at the same viewpoint. Check window edges, lighting and any objects that should have stayed in place."),
    "remove": ("Use an image you have permission to edit. Identify the items to remove and describe which surfaces and fixtures should remain.",
               "Inspect the floor and wall area behind the removed object. Keep the unedited photo for listing or condition records."),
}

SOLUTION_CATALOG_FILTERS = {
    "homeowners": {"beds": 3, "floors": 1},
    "interior-designers": {"beds": 2, "floors": 1},
    "real-estate": {"beds": 3, "floors": 2},
    "architects": {"beds": 4, "floors": 2},
    "students": {"beds": 2, "floors": 1, "w": 30, "d": 40},
    "design-enthusiasts": {"beds": 3, "floors": 1, "w": 40, "d": 60},
}


RESOURCE_DESTINATIONS = {
    "Inspiration": "/resources/community-gallery",
    "Blog & guides": "/resources/guides",
    "User guide": "/resources/guides/ai-house-design-user-guide",
}

_user_guide = SECTIONS["user-guide"]
PAGES[RESOURCE_DESTINATIONS["User guide"]] = Page(
    _user_guide.title, _user_guide.intro, _user_guide.topics,
    ("Start in the designer", "/designer"), *PLAN, ("/resources/guides", "/features/floor-plan-editor"),
)
PUBLIC_PATHS += (RESOURCE_DESTINATIONS["User guide"],)


def photo_preset(href):
    url = urlsplit(href)
    if url.path != "/design-studio/":
        return None
    query = parse_qs(url.query)
    group = query.get("group", [""])[0]
    name = query.get("preset", [""])[0]
    details = PHOTO_TASKS.get(group, {}).get(name)
    return (name, *details) if details else None

PHOTO_PAGE_VISUALS = {
    "/use/ai-kitchen-design": ("real-photos/isometric-3d-interior-kitchen-living-room.jpg",
                               "Isometric concept showing a kitchen island and adjoining living area"),
    "/use/ai-bedroom-design": ("real-photos/angular-modern-house-trees-top-view.jpg",
                               "Cutaway showing a furnished bedroom and terrace"),
    "/use/ai-bathroom-design": ("real-photos/white-minimalist-apartment-3d-plan.jpg",
                                "Top-down apartment layout showing the bathroom next to the bedroom"),
    "/features/tools/window-design": ("real-photos/modern-glass-two-storey-house-cutaway.jpg",
                                      "Two-storey cutaway showing glazing and window placement"),
    "/features/tools/ceiling-design": ("real-photos/modern-two-storey-loft-house-glass.jpg",
                                       "Double-height loft showing upper glazing and the interior ceiling"),
    "/features/tools/flooring-design": ("features/interior-design-before-1200.webp",
                                        "Empty room with an exposed oak floor and daylight from a side window"),
}
for path, (filename, description) in PHOTO_PAGE_VISUALS.items():
    PAGES[path] = replace(PAGES[path], image=filename, alt=description)

# Existing bookmarked tool URLs lead to the same named workflow as the menu.
PHOTO_ENTRY_POINTS = {
    ("interiors", "Interior style transfer"): "/features/interior-design",
    ("interiors", "Kitchen design"): "/use/ai-kitchen-design",
    ("interiors", "Bathroom design"): "/use/ai-bathroom-design",
    ("interiors", "Bedroom design"): "/use/ai-bedroom-design",
    ("interiors", "Living room design"): "/use/ai-living-room-design",
    ("interiors", "Office design"): "/use/ai-office-design",
    ("outdoor-design", "House exterior"): "/features/exterior-design",
    ("outdoor-design", "Backyard design"): "/use/ai-backyard-design",
    ("visualization", "Virtual staging"): "/features/virtual-staging",
    ("visualization", "Sketch to render"): "/features/sketch-to-render",
}
FINISH_SURFACES = {
    "/features/interior-design": "a wall or another surface",
    "/features/exterior-design": "part of the facade",
    "/features/material-color-swap": "the surface you want to recolour",
    "/features/tools/wall-design": "a wall",
    "/features/tools/window-design": "the window trim",
    "/features/tools/ceiling-design": "the ceiling",
    "/features/tools/flooring-design": "the floor",
    "/features/tools/interior-paint": "a wall",
    "/features/tools/exterior-paint": "part of the facade",
    "/use/ai-kitchen-design": "cabinet fronts or a backsplash",
    "/use/ai-bathroom-design": "a wall or vanity",
    "/use/ai-bedroom-design": "a wall or built-in unit",
    "/features/tools/room-design-concept": "a wall or a furniture surface",
    "/features/tools/home-decor-ideas": "a wall or a furniture surface",
    "/use/ai-living-room-design": "a wall or a furniture surface",
    "/use/ai-office-design": "a wall or a desk surface",
    "/use/ai-closet-design": "a storage unit or wall",
}


ROOM_ANIMATION = "/features/image-to-video"
PAGES[ROOM_ANIMATION] = Page(
    "Room Photo to Video",
    "Turn your own room photo into a short camera move, or animate a transition between two photos. Preview and download the result in your browser.",
    (
        ("Plan the shot", "Use one photo for a pan or zoom. For a furnished-to-empty comparison, take both photos from the same position and height."),
        ("Choose the framing", "Use landscape for presentations and portrait for a reel. Keep the main furniture or architectural detail near the middle before making a vertical crop."),
        ("Prepare the export", "The editor records an eight-second, silent video. The original photos stay in your browser. This is a presentation made from two-dimensional images."),
    ),
    ("Open the animation editor", "#room-animation"), *ROOM,
    ("/features/interior-design", "/features/virtual-staging", "/resources/guides/video-planning"), "feature",
)
PAGES["/features/home-addition"] = Page(
    "Home Addition Visualizer",
    "Use an exterior photo and a measured brief to compare a garage, room extension, covered terrace or an added storey.",
    (
        ("Measure the connection", "Record the height of the existing eaves and floor, where the wall meets the new volume, and which windows and doors must remain."),
        ("Compare two views", "Keep the source photograph with each concept. Check both the street elevation and the route from the new room to the rest of the house."),
        ("Prepare a technical review", "Put the site dimensions and the preferred concept next to each other. Have a qualified professional check structure, setbacks, drainage and approvals."),
    ),
    ("Open exterior photo workflow", task("outdoor-design", "Home addition")), *HOUSE,
    ("/features/exterior-design", "/resources/roof-elevation-guides", "/features/floor-plan-editor"), "feature",
)
ALIASES.update({
    "/features/room-animation": ROOM_ANIMATION,
    "/use/ai-room-animation": ROOM_ANIMATION,
    "/features/image-to-dxf": "/features/image-to-cad",
    "/features/furniture-generator": "/features/tools/furniture-generator",
    "/use/ai-home-addition": "/features/home-addition",
})
PUBLIC_PATHS += (ROOM_ANIMATION, "/features/home-addition")
PHOTO_ENTRY_POINTS[("outdoor-design", "Home addition")] = "/features/home-addition"
MEDIA_EXAMPLES = {
    "/features/ai-house-design": (
        ("collections/house-design-plan.webp", "Dimensioned house plan with interior furniture and surrounding gardens"),
        ("builder-preview.webp", "Interactive builder showing a furnished model and the surrounding plot"),
    ),
    "/features/floor-plan-generator": (
        ("real-photos/2d-floor-plan-two-bedroom-house.jpg", "Two-bedroom plan with labelled spaces"),
        ("real-photos/2d-floor-plan-3d-interior-split-view.jpg", "Dimensioned floor plan alongside a furnished 3D view"),
    ),
    "/features/image-to-cad": (
        ("real-photos/2d-floor-plan-house-garage-garden.jpg", "Measured floor plan showing house, garage and garden"),
    ),
    "/features/tools/furniture-generator": (
        ("real-photos/isometric-3d-interior-kitchen-living-room.jpg", "Kitchen and living-room furniture arranged in an isometric concept"),
        ("features/interior-design-after-1200.webp", "Living room concept showing timber furnishings and a sage sofa"),
    ),
    "/features/home-addition": (
        ("house-white.webp", "Modern two-storey house with timber cladding and a covered opening"),
        ("real-photos/modern-villa-swimming-pool-terrace-3d.jpg", "Covered terrace and pool beside a contemporary home"),
    ),
}


# ---------------------------------------------------------------------------
# Dec 2026 rebuild — workbench sections (see BUILD-PLAN.md in the rebuild
# workspace). Each core/workbench_*.py module is pure data: WORKBENCH maps a
# page path to its tool panel + marketing sections, PAGE_ADDITIONS maps a path
# to the Page fields to add or replace, ALIASES_ADD / COMPARISON_ADD /
# MENU_FIXES extend the matching tables, and IMAGES_NEEDED lists images a
# section still needs. Imports are defensive so the app keeps running while
# a section module is still being written. SOLUTIONS_ADD, HOMEPAGE_NOTES and
# EXTRAS_MAP are collected here for the parent to apply (homepage/footer
# edits cannot be expressed as a PAGES entry).
# ---------------------------------------------------------------------------
WORKBENCH = {}
_SOLUTIONS_ADD = {}
HOMEPAGE_NOTES = []
EXTRAS_MAP = []
for _wb_module in ("workbench_interior", "workbench_exterior", "workbench_3d",
                   "workbench_floorplans", "workbench_extras", "workbench_tour"):
    try:
        _wb_mod = __import__("core." + _wb_module, fromlist=["WORKBENCH"])
    except ImportError:
        continue
    WORKBENCH.update(getattr(_wb_mod, "WORKBENCH", {}))
    _PAGE_ADDITIONS = getattr(_wb_mod, "PAGE_ADDITIONS", {})
    ALIASES.update(getattr(_wb_mod, "ALIASES_ADD", {}))
    COMPARISON_IMAGES.update(getattr(_wb_mod, "COMPARISON_ADD", {}))
    LEGACY_FEATURE_LABELS.update(dict(getattr(_wb_mod, "MENU_FIXES", [])))
    _SOLUTIONS_ADD.update(getattr(_wb_mod, "SOLUTIONS_ADD", {}))
    HOMEPAGE_NOTES.extend(getattr(_wb_mod, "HOMEPAGE_NOTES", []))
    EXTRAS_MAP.extend(getattr(_wb_mod, "EXTRAS_MAP", []))
    # PAGE_ADDITIONS: build new Pages, or replace only the fields a partial
    # dict provides on an existing Page.
    for _wb_path, _wb_fields in _PAGE_ADDITIONS.items():
        _existing = PAGES.get(_wb_path)
        if _existing is None:
            PAGES[_wb_path] = Page(
                title=_wb_fields["title"],
                summary=_wb_fields["summary"],
                sections=tuple(_wb_fields.get("sections", ())),
                action=tuple(_wb_fields["action"]) if "action" in _wb_fields else ("Open the tool", "#tool-panel"),
                image=_wb_fields.get("image", "preview-default.jpg"),
                alt=_wb_fields.get("alt", _wb_fields["title"]),
                related=tuple(_wb_fields.get("related", ())),
                kind=_wb_fields.get("kind", "feature"),
            )
        else:
            _wb_kw = {}
            for _wb_key in ("title", "summary", "sections", "action", "image", "alt", "related", "kind"):
                if _wb_key in _wb_fields:
                    _wb_kw[_wb_key] = tuple(_wb_fields[_wb_key]) if _wb_key in ("sections", "related", "action") else _wb_fields[_wb_key]
            PAGES[_wb_path] = replace(_existing, **_wb_kw)
    # Keep /ai-studio cards in sync: refresh the FEATURE_ROWS row for any
    # page this module touched (title/summary/visual follow the merged Page).
    _wb_rows = []
    for _wb_row in FEATURE_ROWS:
        _wb_row_path = "/features/" + _wb_row[0]
        if _wb_row_path in _PAGE_ADDITIONS and _wb_row_path in PAGES:
            _wb_page = PAGES[_wb_row_path]
            _wb_sections = _wb_page.sections
            _wb_rows.append((
                _wb_row[0], _wb_page.title, _wb_page.summary,
                _wb_page.action[1], (_wb_page.image, _wb_page.alt),
                _wb_sections[0][1] if _wb_sections else "",
                _wb_sections[-1][1] if len(_wb_sections) > 1 else "",
            ))
        else:
            _wb_rows.append(_wb_row)
    FEATURE_ROWS = tuple(_wb_rows)
    # New pages also need a FEATURE_ROWS row so /ai-studio lists them
    # (studio_workspace.tools reads FEATURE_ROWS at request time).
    _wb_new_rows = []
    for _wb_path in _PAGE_ADDITIONS:
        if _wb_path.startswith("/features/") and not any(
                "/features/" + _row[0] == _wb_path for _row in FEATURE_ROWS):
            _wb_page = PAGES[_wb_path]
            _wb_sections = _wb_page.sections
            _wb_new_rows.append((
                _wb_path[len("/features/"):], _wb_page.title, _wb_page.summary,
                _wb_page.action[1], (_wb_page.image, _wb_page.alt),
                _wb_sections[0][1] if _wb_sections else "",
                _wb_sections[-1][1] if len(_wb_sections) > 1 else "",
            ))
    if _wb_new_rows:
        FEATURE_ROWS = FEATURE_ROWS + tuple(_wb_new_rows)
    # New pages go on the sitemap (aliases stay out of PUBLIC_PATHS).
    for _wb_path in _PAGE_ADDITIONS:
        if _wb_path not in PUBLIC_PATHS:
            PUBLIC_PATHS += (_wb_path,)
# SOLUTIONS_ADD: related-link additions on existing solution pages.
for _wb_solution, _wb_add in _SOLUTIONS_ADD.items():
    _wb_sol_path = "/solutions/" + _wb_solution
    if _wb_sol_path in PAGES:
        _wb_sol_page = PAGES[_wb_sol_path]
        _wb_related = tuple(dict.fromkeys((*_wb_sol_page.related, *_wb_add.get("related_add", ()))) )
        PAGES[_wb_sol_path] = replace(_wb_sol_page, related=_wb_related)
# Tag Edit-tab picker groups so the template can split Design / Edit panels.
for _wb in WORKBENCH.values():
    for _wb_group in _wb.get("groups", []):
        if _wb_group.get("id") in ("edit-mode", "quick-action"):
            _wb_group.setdefault("tab", "edit")
