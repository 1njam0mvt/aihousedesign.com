"""Editorial sections for the design directory. Links identify the actual next action."""
from dataclasses import dataclass
from urllib.parse import urlencode


@dataclass(frozen=True)
class Section:
    title: str
    intro: str
    topics: tuple
    links: tuple


SECTIONS = {
    "floor-plans": Section(
        "Floor plans and CAD preparation",
        "Turn a measured sketch into a layout you can compare in plan, elevation and 3D.",
        (
            ("Create or edit a floor plan", "Start with plot width, depth, entrance direction and bedroom count. Generate two layouts with the same footprint. Compare the route from the entrance to the kitchen before changing the room count."),
            ("Sketch or image to floor plan", "Mark one measured wall on the sketch. Label windows, stairs and fixed plumbing. Enter the dimensions in the designer and compare the generated footprint with the reference."),
            ("Floor plan to elevation and 3D", "Read the flat plan first. Open the same catalog design in 3D to see which walls line up between floors, then inspect its exterior views for window positions."),
            ("Image to DXF or DWG", "For a CAD handoff, include the original sketch, units and a measured reference length. In the plan studio, set the canvas width in metres, trace the walls and export DXF or DWG. Check a known dimension in your CAD editor before sharing."),
            ("Furniture layout and plan optimization", "Draw the largest piece of furniture first. Check the door swing and the walking route past it. For an office or real estate floor plan, label work zones and distinguish measured rooms from proposed partitions."),
        ),
        (("Create a floor plan", "/designer"), ("Browse dimensioned plans", "/gallery"), ("Read the floor plan guide", "/floor-plan-creator/"))),
    "interiors": Section(
        "Interior design and room planning",
        "Plan the room around its daily tasks, then compare furnishings, surfaces and lighting.",
        (
            ("Room makeovers and style transfer", "For a room refresh, photograph one fixed viewpoint and list what stays. For a clean-room reference, temporarily clear loose objects. Choose a reference interior and borrow one material, one colour and one lighting idea. Repeat the view to judge the change."),
            ("Furniture, doors and windows", "List the pieces to keep, remove or replace. Model the largest pieces in the builder before buying furniture. Mark window sills and door swings on the plan to check that desks, cabinets and sofas fit."),
            ("Paint, walls, ceilings and floors", "Compare two finish palettes against the same floor and daylight. View actual paint samples beside the window and under evening lighting. Use the builder finish controls to compare broad material choices."),
            ("Kitchen and dining", "Trace a meal from food storage to preparation, washing and serving. Check that an open drawer or dining chair leaves room for someone to pass."),
            ("Living rooms, bedrooms and bathrooms", "Lay out a living room around both conversation and circulation. In a bedroom, check access to wardrobes with the bed in place. In a bathroom, mark the door swing alongside the shower and basin."),
            ("Offices, classrooms, gyms and restaurants", "Place desks, teaching surfaces, equipment or dining tables at their measured sizes. Sketch how people arrive, use the space and leave. Use the plan as a brief for a professional review of a public space."),
            ("Kids' rooms and holiday decor", "Leave an open play area and keep storage reachable. For temporary decorations, pick a focal point and keep doors and walking routes clear."),
        ),
        (("Explore six room references", "/#interior-rooms"), ("Arrange furniture in 3D", "/builder"), ("Compare design references", "/gallery#design-references"))),
    "outdoor-design": Section(
        "Exterior and landscape design",
        "Work from the site boundary inward to connect the house, garden and outdoor rooms.",
        (
            ("Backyards, gardens and landscape plans", "Mark the entrance, existing trees, sunny corners and places where water collects. Draw routes between the door, seating and planting beds before choosing finishes."),
            ("Patios, decks and garages", "Draw the outdoor table with its chairs pulled out. Leave a separate route to the garden and check where a garage door, steps or a parked vehicle would interrupt it."),
            ("Exterior paint and elevation renders", "Compare the same elevation in two palettes. Keep the roof and window frames constant to see the effect of the wall colour, then check the palette in daylight on the actual facade."),
            ("Storefronts and home additions", "Sketch the existing openings and roofline first. Overlay the proposed entrance, sign or extra room. Compare the new massing from the street and mark where it connects to the existing building."),
        ),
        (("Explore house elevations", "/elevation-design/"), ("Inspect exterior renders", "/gallery/3d-renders"), ("Plan the house boundary", "/builder"))),
    "visualization": Section(
        "3D visualization, staging and walkthroughs",
        "Choose the view that answers your design question, from a cutaway to a street-level elevation.",
        (
            ("3D models and room perspectives", "Generate a house from plot dimensions, then rotate the model to inspect its massing. Compare a top-down plan with an oblique cutaway to see which spaces connect across levels."),
            ("Showrooms and virtual staging", "Start with the same floor layout in the builder. Add seating and storage, then save a view. Change the furniture arrangement and export a second view from the same angle for comparison."),
            ("Image to video and walkthroughs", "For a walkthrough storyboard, choose an entry view, a transition and a destination. Keep camera height consistent. Visit the homepage walkthrough to explore the sequence before choosing stills for a presentation."),
            ("Imported models, AR and property scans", "When exchanging a model with another application, record its units, axis orientation and one known dimension. For an AR or scan-based project, verify that dimension on site before using the scan as a layout reference. Here you can build a concept from measurements."),
        ),
        (("Explore the 3D showroom", "/gallery/3d-renders"), ("Open the walkthrough", "/#videoExpMaster"), ("Build a staged model", "/builder"))),
    "projects": Section(
        "Projects, inspiration and design resources",
        "Build a reference board and turn it into a brief you can discuss with your designer.",
        (
            ("Project briefs and mood boards", "Choose one layout, one finish reference and one lighting reference. Write a sentence beneath each explaining the decision it supports. Record your plot dimensions beside the images."),
            ("Design ideas and collections", "For a boho living room, compare woven textures against a quiet wall colour. For a pink bedroom, compare a single accent wall with textiles in the same hue. Save the reference that works with the light in your room."),
            ("Learning, workshops and help", "Use one house plan as a study exercise. Sketch its circulation, compare it with the 3D view and record one change. The guides and FAQ cover the designer, exports and the assumptions behind the estimates."),
            ("Hiring a designer and sourcing furniture", "Prepare a dimensioned plan, a reference board and a list of decisions you need help with. Ask prospective designers for relevant examples and the drawings included. Check furniture dimensions against doors and stairs before ordering."),
        ),
        (("Browse the inspiration gallery", "/gallery#design-references"), ("Read design guides", "/guides/"), ("Ask the design assistant", "/designer"), ("Visit the help center", "/faq"))),
    "teams": Section(
        "Design workflows for schools and teams",
        "Use the same project brief to compare ideas across a classroom, studio or client review.",
        (
            ("School and studio exercises", "Give each participant the same plot and room list. Have them present a floor plan and one 3D view, then explain a trade-off between daylight, circulation and privacy."),
            ("Product configuration and collaboration", "Keep the floor layout fixed while comparing finishes, furniture or roof choices. Label each exported view with its option and date so the team can comment on a specific decision."),
            ("Enterprise, partnership and API enquiries", "For an integration request, describe the input you have, the output format you need and the number of projects involved. Use the contact form to discuss feasibility. Public catalog statistics are available as JSON."),
        ),
        (("Try the 3D configurator", "/builder"), ("Inspect the catalog statistics", "/api/stats"), ("Contact the site team", "/contact"))),
    "challenges": Section(
        "Interior design challenges",
        "Try a self-guided brief, then compare two layouts against the same constraints.",
        (
            ("Laundry room challenge", "Fit washing, sorting, drying and folding into one room. Draw the route of a basket from the door through each task. In your second layout, change the folding surface and compare the walking distance."),
            ("Compact apartment challenge", "Plan a living room that also seats four for dinner. Make one version with a fixed dining table and another with a folding table. Compare the path from the entrance to the sofa when every seat is occupied."),
            ("Bedroom lighting challenge", "Keep the bed and wardrobe fixed. Design one evening arrangement for reading and another for winding down. Mark where a person can reach the light controls from the door and bed."),
            ("Review and completed projects", "Save both versions with the brief and date. Ask a reviewer to choose the layout that best meets the brief and explain why. Archive the selected version with that explanation for your next project."),
        ),
        (("Start a challenge layout", "/builder"), ("See before-and-after examples", "/#before-after"))),
    "access": Section(
        "Platforms, pricing and site information",
        "Find the web tools, export options and project information in one place.",
        (
            ("Web access and devices", "Open the designer in a browser on a phone, tablet or computer. A larger screen makes side-by-side plan comparison easier. You can share a catalog design by copying its page address."),
            ("Pricing and project costs", "The designer and builder are free to use without an account. The estimate on a house design covers a rough construction budget. For a repair or remodel, list the actual work and request itemized local quotes."),
            ("Company information and support", "Read how the catalog generates its plans and estimates, or contact the team with a correction, project story or partnership enquiry. The privacy and terms pages explain how the site handles data and use of the tools."),
        ),
        (("Explore the cost estimator", "/#cost-estimator"), ("Read the methodology", "/methodology"), ("Read the privacy policy", "/privacy"), ("Contact the team", "/contact"))),
}

# Named entry points all use the same image editor. Prompts remain editable.
PHOTO_TASKS = {
    "interiors": {
        "Interior style transfer": ("redesign", "Restyle this interior in warm contemporary materials. Keep the original openings and room dimensions."),
        "Holiday decor": ("redesign", "Add seasonal decorations to this room while keeping doors and walkways clear."),
        "Furniture generator": ("generate", "Design a compact oak storage bench for an entryway. Show its joinery and scale."),
        "Furniture visualizer": ("redesign", "Stage this room with a sofa and coffee table sized for the available space."),
        "Furniture replacement": ("redesign", "Replace the seating with a smaller upholstered sectional in the same position."),
        "Furniture removal": ("remove", "Remove the freestanding furniture and restore the floor and walls behind it."),
        "Door and window design": ("redesign", "Compare a timber-framed door and matching window trim within the existing openings."),
        "Interior paint": ("redesign", "Repaint the walls a muted sage green. Preserve the floor, trim and daylight."),
        "Wall and ceiling design": ("redesign", "Add a subtle wall panel detail and a ceiling lighting scheme to this room."),
        "Flooring design": ("redesign", "Replace the floor finish with oak planks, following the perspective of the room."),
    },
    "outdoor-design": {
        "House exterior": ("redesign", "Refresh the facade with timber accents and retain the window openings."),
        "Landscape design": ("redesign", "Plan a path and layered planting between the entrance and garden."),
        "Backyard design": ("redesign", "Create a backyard seating area with a clear route from the house."),
        "Garden planner": ("redesign", "Arrange planting beds and a garden path inside the visible boundary."),
        "Patio design": ("redesign", "Add a paved patio with a table, shade and a clear route to the door."),
        "Deck design": ("redesign", "Visualize a low timber deck connected to the existing entry."),
        "Exterior paint": ("redesign", "Change the facade paint to warm grey while retaining brick and roof finishes."),
        "Roof design": ("redesign", "Redesign this roof in a standing-seam metal finish. Keep the house facade, windows and doors."),
        "Pool design": ("redesign", "Add a rectangular pool with a paved terrace beside this house. Keep the facade and the garden layout."),
        "Driveway design": ("redesign", "Redesign this driveway in stone pavers with a clear route to the entrance. Keep the house facade."),
        "Fence design": ("redesign", "Replace the fence with a timber design that matches the house. Keep the garden and the entrance path."),
        "Elevation to render": ("redesign", "Interpret this elevation drawing as a daylight exterior concept render."),
        "Storefront design": ("redesign", "Refresh the storefront entrance, window display and sign area."),
        "Home addition": ("redesign", "Visualize a single-storey addition connected to the existing roofline."),
    },
    "visualization": {
        "Room perspective": ("redesign", "Show a conceptual view of this room from the opposite corner."),
        "Virtual staging": ("redesign", "Furnish this vacant room for a listing while retaining its existing finishes."),
    },
}
for room in ("Kitchen", "Living room", "Bedroom", "Bathroom", "Office", "Classroom", "Restaurant",
             "Laundry room", "Gym", "Kids' room"):
    PHOTO_TASKS["interiors"][room + " design"] = ("redesign", f"Redesign this {room.lower()} to improve circulation, storage and task lighting.")


PHOTO_TASKS["interiors"].update({
    "Room design concept": ("generate", "Create an interior design concept with practical circulation, storage and layered lighting."),
    "Home decor ideas": ("generate", "Create a home decor concept with a coordinated palette, lighting and furnishings."),
    "Window design": ("redesign", "Update the window frames and treatments while preserving the existing openings."),
    "Ceiling design": ("redesign", "Propose ceiling finishes and layered lighting while preserving the room proportions."),
    "Wall design": ("redesign", "Explore wall panelling and paint finishes. Preserve the openings and original perspective."),
})
PHOTO_TASKS["visualization"].update({
    "Photo enhancer": ("redesign", "Improve exposure, colour balance and fine detail while preserving the composition."),
    "Sketch to render": ("redesign", "Create an architectural concept rendering from this sketch. Retain the layout and openings."),
})

SOLUTIONS = (
    ("interior-designers", "Interior designers", "Compare two finish directions using a photo from the same viewpoint for a client review.", "/design-resources/interiors/"),
    ("homeowners", "Homeowners", "Try new finishes on a photo and use the cost estimator to start a remodel budget.", "/#cost-estimator"),
    ("real-estate", "Real estate", "Explore furniture layouts for vacant rooms and disclose conceptual staging when sharing listing imagery.", "/design-resources/visualization/"),
    ("architects", "Architects", "Trace a measured sketch, inspect the layout in 3D and export a CAD drawing for review.", "/design-studio/#planStudio"),
    ("students", "Students", "Turn a studio brief into a plan and explain how circulation, daylight and privacy shaped it.", "/design-resources/teams/"),
    ("design-enthusiasts", "Design enthusiasts", "Collect room references and build a concept around a finish palette you want to explore.", "/gallery#design-references"),
)

COMPARISONS = (
    ("Twinmotion", "Compare real-time scene presentation with browser-based early layout exploration.", "/builder"),
    ("Magnific", "Compare dedicated image upscaling with AI editing for exposure, colour and composition.", "/design-resources/enhancement/"),
    ("Enscape", "Compare model-linked rendering with an independent 3D concept builder.", "/builder"),
    ("Topaz", "Compare dedicated photo restoration and upscaling with a workflow for generating design concepts from photos.", "/design-resources/enhancement/"),
    ("V-Ray", "Compare detailed material and lighting control with rapid image-based concept exploration.", "/design-resources/visualization/"),
    ("Lumion", "Compare full scene rendering and animation with a quick planning and presentation workflow.", "/design-resources/visualization/"),
)

SECTIONS.update({
    "solutions": Section("Design solutions by role", "Choose a workflow for your project and open the tools that support it.", (), ()),
    "comparisons": Section("Design software comparisons", "Compare which workflows suit a concept, a client presentation or final rendering.", (), ()),
    "enhancement": Section("Photo enhancement and image upscaling", "Prepare architectural images for presentations and review.", (
        ("Image upscaling", "Start with the original export. Use a dedicated upscaler when you need a larger pixel size, then check window edges, material textures and text at full size."),
        ("Photo enhancement", "Use the photo studio to explore changes to lighting and colour, then compare the result against the source to catch unwanted changes."),
    ), (("Open the photo studio", "/design-studio/#photo-studio"),)),
})


def photo_link(label, task, group="interiors"):
    return label, "/design-studio/?" + urlencode({"group": group, "task": task}) + "#photo-studio"


PLAN_STUDIO = "/design-studio/#planStudio"
FEATURE_GROUPS = (
    ("Interior design", (
        photo_link("Interior remodel", "Interior style transfer"),
        photo_link("AI room design", "Room design concept"),
        photo_link("Living room design", "Living room design"),
        ("Room planner", "/builder"),
        photo_link("Kitchen design", "Kitchen design"),
        photo_link("Bathroom design", "Bathroom design"),
        photo_link("Bedroom design", "Bedroom design"),
        photo_link("Home decor ideas", "Home decor ideas"),
        photo_link("Window design", "Window design"),
        photo_link("Flooring design", "Flooring design"),
        photo_link("Ceiling design", "Ceiling design"),
        photo_link("Wall design", "Wall design"),
    )),
    ("Exterior design", (
        photo_link("Exterior renovator", "House exterior", "outdoor-design"),
        photo_link("Landscaping", "Landscape design", "outdoor-design"),
        photo_link("Garden design", "Garden planner", "outdoor-design"),
        photo_link("Backyard design", "Backyard design", "outdoor-design"),
        ("Home addition", "/features/home-addition"),
    )),
    ("Floor plans", (
        ("Floor plan creator", PLAN_STUDIO), ("Floor plan editor", PLAN_STUDIO),
        ("AI floor plan generator", "/designer"), ("House plan generator", "/designer"),
        ("Plan visualizer", "/gallery"), ("Floor plan to 3D", "/design-studio/#studioPreview"),
        ("3D room planner", "/builder"), ("Sketch to floor plan", PLAN_STUDIO),
        ("Image to CAD", PLAN_STUDIO), ("Floor plan guide", "/floor-plan-creator/"),
        ("Floor plan gallery", "/gallery"),
        ("Image to DXF / DWG", "/image-to-dxf"),
    )),
    ("Furniture and staging", (
        photo_link("Virtual staging", "Virtual staging", "visualization"),
        photo_link("Furniture design", "Furniture generator"),
        photo_link("Furniture replacement", "Furniture replacement"),
        photo_link("Furniture try-on", "Furniture visualizer"),
        photo_link("Furniture removal", "Furniture removal"),
    )),
    ("3D & Visualization", (
        ("Image to Video", "/features/image-to-video"),
        ("3D Model Generator", "/features/3d-model-generator"),
        ("3D Showroom", "/features/3d-showroom"),
        ("Room Perspective Changer", "/features/room-perspective-changer"),
        ("Virtual Staging AI", "/features/virtual-staging"),
        ("Real Estate 3D Walkthrough", "/features/3d-video-walkthrough"),
    )),
    ("Visualization", (
        photo_link("Sketch to render", "Sketch to render", "visualization"),
        photo_link("Paint color visualizer", "Exterior paint", "outdoor-design"),
    )),
    ("3D", (("3D renders gallery", "/gallery/3d-renders"),)),
    ("Video", (("Home construction film", "/#buildModel"), ("Video planning guide", "/design-resources/visualization/#video-planning"))),
    ("Image enhancement", (
        ("Image upscaling guide", "/design-resources/enhancement/"),
        photo_link("Photo enhancer", "Photo enhancer", "visualization"),
        photo_link("Object removal", "Furniture removal"),
    )),
)

RESOURCE_LINKS = (
    ("Inspiration", "Browse house, room and floor plan references.", "/gallery#design-references"),
    ("Blog & guides", "Read design articles, planning tips and prompt examples.", "/guides/"),
    ("User guide", "Learn how to start a design, build in 3D and export your work.", "/design-resources/user-guide/"),
)

SECTIONS["user-guide"] = Section("AI House Design user guide", "Follow the design workflow from a project brief to an export.", (
    ("Write a brief", "Record plot dimensions, entrance direction and the rooms you need. List furniture or fixed openings that must stay."),
    ("Generate a starting plan", "Open the designer and enter your dimensions and room preferences. Compare the suggestions before selecting a direction."),
    ("Inspect the layout in 3D", "Use the builder to check room relationships, roof and furniture options from multiple angles."),
    ("Test finishes and furnishings", "Upload a reference photo in the design studio and describe what should change and what should stay."),
    ("Export and review", "Save a project or export a traced plan. Check all measurements and have a qualified professional review drawings for construction."),
), (("Open the designer", "/designer"), ("Open the plan studio", PLAN_STUDIO), ("Visit help and FAQ", "/faq")))

# Search topics are addressed in visible guides on the matching resource pages.
SEARCH_GUIDES = {
    "interiors": (
        ("Interior design ideas for each room", "Good home interior design starts with the room's daily use. For bedroom interior design and master bedroom interior updates, leave space around the bed and test wardrobe design against the door swing. Compare living room designs with the sofa facing a window or TV unit. For interior design in a living room, keep a clear path between doors even when guests are seated."),
        ("Kitchen, bathroom and dining room design", "For interior design in a kitchen, compare a straight run with a modular kitchen design around existing plumbing. In bathroom interior design, sketch the shower, basin and door swing together. For dining room design, allow room for chairs to pull out. In kids bedroom design, reserve a clear play area and make storage reachable."),
        ("Home decor ideas, lighting and finishes", "Start with wall paint color ideas and view swatches in morning and evening light. Match wall decor to the furniture below it. Choose home lighting ideas for tasks before accents, then sketch any false ceiling design around the fixtures. For aesthetic room decor, repeat one material and leave a clear focal point. For home office setup ideas, place the screen to reduce window glare and test the reach to outlets before deciding where the desk goes."),
        ("Interior design styles to compare", "Scandinavian interior design uses soft light and pale timber. Japandi interior design pairs pared-back forms with natural texture. For boho home decor, layer woven textiles. Farmhouse decor can use timber and linen, while a mid-century modern interior can use tapered furniture and warm wood. Industrial interior design can balance metal and concrete with softer finishes. For traditional Indian home decor or contemporary Indian interiors, choose textiles and craft details that suit the room's light."),
        ("Apartment, villa and renovation ideas", "In apartment interior design, measure walking space before adding storage. For 1BHK interior design, plan furniture that can serve two purposes. For 2BHK interior design and 3BHK interior design, compare how bedrooms connect to common rooms. For villa interior design, coordinate materials across levels. For home renovation ideas or a home makeover, separate furniture and decor changes from structural work."),
        ("Working with a home designer or decorator", "If you searched for an interior designer near me, assemble a measured plan, room photos and a budget before contacting a local professional. A home decorator can help with furnishings and finishes. A home designer can help you explore layouts. Ask what drawings, revisions and site visits their fee covers."),
    ),
    "floor-plans": (
        ("Choose a 2D or 3D house plan", "Use a 2D house plan to check room dimensions, door swings and circulation. A 3D house plan helps explain stairs, ceiling heights and room connections. Compare a 2BHK house plan or 2 bedroom house plan against a 3BHK house plan, 3 bedroom house plan or 4BHK house plan using the same plot dimensions. In a small house floor plan, compare an open concept floor plan with enclosed rooms for noise, privacy and storage."),
        ("Orientation and Vastu house plans", "Mark the street and north arrow before comparing an east facing house plan, north facing house plan, west facing house plan or south facing house plan. If your brief includes a Vastu house plan, list the preferences alongside daylight, ventilation and street access. Check how each option affects the daily route through the house."),
        ("From a floor plan to a construction brief", "Collect architectural house plans that match the site width and access. Mark assumptions on each concept, including window positions and stair clearance. A house construction plan needs verified site dimensions and professional review before it can be used on site."),
    ),
    "outdoor-design": (
        ("House front design and elevations", "For normal house front elevation designs, align windows and doors with the floor plan. A modern house exterior can use shaded glazing and simple volumes, while a contemporary house exterior can combine several materials. In a modern villa elevation, test roof overhangs and privacy before choosing finishes."),
        ("Home design by scale, material and budget", "Compare a simple house design or budget home design using a compact footprint and repeatable openings. For small home design or tiny house design, check storage and furniture clearances. In a simple home design, use a short route from the entrance to the kitchen and keep the roof shape easy to understand. For luxury home design or luxury house design, compare arrival, daylight and outdoor connections. Try modern home design, contemporary home design and minimalist home design with the same footprint to see how the facade and material palette change."),
        ("House types and exterior materials", "For a duplex house design or two floor house design, line up the stairs and plumbing between levels. A single floor house design or bungalow design can simplify circulation. For a village house design, farmhouse design or kothi design, match the entrance and outdoor space to the plot. Wooden house design and container house design call for different insulation, moisture and structural checks."),
        ("Garden and boundary design", "Coordinate house gate design and boundary wall design with the pedestrian route and vehicle turning space. For front yard design and backyard landscaping ideas, map sun, shade and drainage first. Balcony garden ideas can use movable planters. For terrace garden design, check waterproofing, drainage and roof loads before placing soil or large containers."),
    ),
    "visualization": (
        ("AI interior design from a photo", "Use an AI room designer for a room makeover and an AI room planner to test a layout. A useful ?redesign my room? AI prompt starts with the change you want, such as adding storage, and lists the features the result should preserve. For an AI interior design from photo workflow, photograph the room once, specify what should stay and compare concepts from the same angle. For AI virtual staging or AI furniture placement, give the tool furniture dimensions and check doors and walking routes in the result."),
        ("AI room design for kitchens, bedrooms and offices", "Give an AI kitchen designer the locations of plumbing and appliances. Ask an AI bedroom designer to keep the windows and wardrobe clear. In an AI living room designer brief, describe the seating and TV position. For AI office design, mention daylight and screen placement. An AI wall color visualizer can compare palettes before you check paint samples in the room."),
        ("AI house plans, exteriors and sketch rendering", "Use an AI floor plan generator or AI house plan generator to explore a brief, then compare the layout in 2D and 3D. For AI exterior house design or AI home exterior design, describe which openings and rooflines should stay. An AI garden design or AI landscape design brief should include existing paths and shade. For sketch to render AI workflows, mark one measured dimension and review the output from an AI architecture generator against the original sketch."),
        ("How to choose a free AI home design workflow", "For free AI home design online, start with the public plan designer. If you are comparing free AI interior design options or looking for the best AI interior design app for your project, run the same room brief in each tool and check output limits, export formats and how accurately the AI room makeover preserves fixed features. For 3D home design AI concepts, compare room relationships in the builder. For a home design AI or house design AI comparison, ask each tool to work with the same plot, room count and orientation."),
    ),
}

SECTIONS["design-by-language"] = Section(
    "Home design and floor plan resources by language",
    "Find a short introduction to house plans and AI room-design workflows in your language.",
    (),
    (("Browse house plans", "/gallery"), ("Start in the AI house designer", "/designer"), ("Open the AI photo studio", "/design-studio/#photo-studio")),
)

LANGUAGE_DESIGN_GUIDES = (
    ("hi-Latn", "ltr", "Ghar ka naksha aur ghar ka design",
     "Makan ka design banane ke liye plot ka naap aur sadak ki disha likhen. Chhota ghar ka design sochte waqt kamre ka design, roshni aur chalne ki jagah dekhen. Modern ghar ka naksha banane ke liye pehle 2D plan aur phir 3D view dekhen."),
    ("es", "ltr", "Diseño de casas y diseño de interiores",
     "Compara planos de casas según las medidas del terreno. Para la decoración de interiores, parte de una foto y conserva puertas y ventanas. El diseño de casas con IA y el diseño de interiores con IA ayudan a explorar ideas antes de revisar las medidas."),
    ("pt", "ltr", "Design de interiores e projetos de casas",
     "Compare projetos de casas pela largura do terreno. Para a decoração de casa, use uma foto com boa luz. A inteligência artificial na arquitetura ajuda a explorar acabamentos e volumes antes da revisão técnica."),
    ("fr", "ltr", "Design d’intérieur et plan de maison",
     "Commencez par un plan de maison coté. Pour la décoration maison, comparez les matériaux sous le même éclairage. En architecture intérieure, l’IA permet de tester des idées à partir d’une photo."),
    ("de", "ltr", "Inneneinrichtung und Hausbau-Planung",
     "Beim Hausbau zuerst den Grundriss planen und Laufwege prüfen. Ein KI-Raumplaner kann Einrichtungsideen aus einem Foto ableiten. Vergleichen Sie die Vorschläge mit den tatsächlichen Raummaßen."),
    ("ar", "rtl", "تصميم داخلي وتصميم منازل",
     "قارن مخططات منازل حسب مساحة الأرض واتجاه المدخل. يساعد تصميم منازل بالذكاء الاصطناعي على تجربة توزيع الغرف والمواد، ثم راجع الأبعاد الفعلية قبل التنفيذ."),
)

SECTIONS["ai-design-tool-comparison"] = Section(
    "How to compare AI home design tools",
    "Use the same house brief, room photo or measured sketch to compare tools on a task you actually need.",
    (
        ("Room makeover benchmark", "If you are comparing Planner 5D AI, Homestyler AI, RoomGPT, Interior AI, Spacely AI, MNML AI, Reimagine Home AI, Collov AI or Decorilla AI, check which workflow each offers for your project. Compare the same room viewpoint and record whether openings stay in place, what file exports are available, and whether professional services are part of the workflow."),
        ("Prompts and concept images", "For a Canva AI interior design or Adobe Firefly room design comparison, use the same photo and note which editing controls each workflow gives you. For Midjourney interior design prompts and Midjourney architecture prompts, name the room or exterior, give the camera angle and list the materials you want to test. Compare the result with the measurements in your brief."),
    ),
    (("Read the house design prompt guide", "/guides/prompts-for-ai-house-design/"), ("Try a photo workflow", "/design-studio/#photo-studio"), ("Compare software workflows", "/design-resources/comparisons/")),
)
