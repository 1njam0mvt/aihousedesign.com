"""Editorial sections for the design directory. Links identify the actual next action."""
from dataclasses import dataclass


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
        "Room cleaner": ("remove", "Remove loose clutter from surfaces and the floor. Keep the installed fixtures."),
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
