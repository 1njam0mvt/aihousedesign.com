"""Existing site imagery mapped to the original navigation labels."""
PLAN = "feature-2d.webp"
MODEL = "builder-preview.webp"
ROOM = "features/interior-design-after-480.webp"
EMPTY = "features/interior-design-before-480.webp"
EXTERIOR = "features/exterior-design-after-480.webp"
GARDEN = "real-photos/modern-villa-swimming-pool-terrace-3d.jpg"
KITCHEN = "real-photos/isometric-3d-interior-kitchen-living-room.jpg"
BEDROOM = "real-photos/angular-modern-house-trees-top-view.jpg"
GLAZING = "real-photos/modern-glass-two-storey-house-cutaway.jpg"
CUTAWAY = "real-photos/2d-floor-plan-3d-interior-split-view.jpg"
FILM = "courtyard-foundation.jpg"
RENDER = "real-photos/modern-house-exterior-pool-3d-render.webp"
BATHROOM = "real-photos/white-minimalist-apartment-3d-plan.jpg"
DUSK = "house-dusk.webp"
PHOTO = "features/image-enhancement-after-480.webp"

MENU_PREVIEWS = {
    "Interior remodel": ROOM,
    "AI room design": "real-photos/before-after-living-room-sketch-furnished.jpg",
    "Room planner": "real-photos/small-top-down-apartment-plan.jpg",
    "Kitchen design": KITCHEN,
    "Bathroom design": BATHROOM,
    "Bedroom design": BEDROOM,
    # Dec 2026 preview-fit fix — "Living room design" had no entry, so the
    # Features menu rendered it as bare text with no thumbnail (every other
    # item has one). The preview file is cut from the site's own living-room
    # photo (static/img/tools/user-living-renovated.webp) at 168x126.
    "Living room design": "img/tools/user-living-renovated.webp",
    "Home decor ideas": ROOM,
    "Window design": GLAZING,
    "Flooring design": EMPTY,
    "Ceiling design": "real-photos/modern-two-storey-loft-house-glass.jpg",
    "Wall design": ROOM,
    "Exterior renovator": EXTERIOR,
    "Landscaping": "real-photos/aerial-3d-floor-plan-modern-house-garden.jpg",
    "Garden design": GARDEN,
    "Home addition": EXTERIOR,
    "Backyard design": "real-photos/large-house-pool-top-down-cutaway-garden.jpg",
    "Floor plan creator": PLAN,
    "Floor plan editor": "real-photos/2d-floor-plan-two-bedroom-house.jpg",
    "AI floor plan generator": PLAN,
    "House plan generator": "collections/house-design-plan.webp",
    "Plan visualizer": "real-photos/3d-floor-plan-top-view-three-bedroom-house.jpg",
    "Floor plan to 3D": CUTAWAY,
    "3D room planner": MODEL,
    "Sketch to floor plan": "real-photos/2d-floor-plan-two-bedroom-house.jpg",
    "Image to CAD": "real-photos/2d-floor-plan-house-garage-garden.jpg",
    "Floor plan guide": PLAN,
    "Floor plan gallery": "real-photos/top-down-three-bedroom-apartment-plan.jpg",
    "Virtual staging": ROOM,
    "Furniture design": KITCHEN,
    "Furniture try-on": ROOM,
    "Furniture removal": EMPTY,
    # Dec 2026 preview-fit fix — the CDP audit of the rendered Features menu
    # found two more bare-text items beside "Living room design": "Furniture
    # replacement" and "Image to DXF / DWG" had no MENU_PREVIEWS entry at all.
    # Same fix as Living room: cut 168x126 thumbnails from the site's own
    # images (furniture-replacement after photo; the single-floor plan the
    # DXF page itself references).
    "Furniture replacement": "img/tools/user-furniture-living-new.webp",
    "Image to DXF / DWG": "collections/single-floor-house-design.webp",
    "Sketch to render": CUTAWAY,
    "Paint color visualizer": EXTERIOR,
    "Room perspective": GLAZING,
    # Dec 2026, 3D & Visualization: the six tools share one nav group
    # (core/design_directory.py). Their labels must match the group
    # exactly so each tool is findable by name.
    "Image to Video": ROOM,
    "3D Model Generator": MODEL,
    "3D Showroom": DUSK,
    "Room Perspective Changer": GLAZING,
    "Virtual Staging AI": ROOM,
    "Real Estate 3D Walkthrough": RENDER,
    "3D model generator": MODEL,
    "3D renders gallery": RENDER,
    "Home construction film": FILM,
    "Room photo to video": ROOM,
    "Video planning guide": "feature-4d.webp",
    "Image upscaling guide": PHOTO,
    "Photo enhancer": PHOTO,
    "Object removal": EMPTY,
    "Interior designers": ROOM,
    "Homeowners": EXTERIOR,
    "Real estate": "real-photos/3d-apartment-living-dining-bedrooms.jpg",
    "Architects": CUTAWAY,
    "Students": PLAN,
    "Design enthusiasts": DUSK,
    "Inspiration": RENDER,
    "Blog & guides": "collections/house-design-plan.webp",
    "User guide": MODEL,
    "Design resources": CUTAWAY,
    "Construction cost estimator": "build-stage-2.webp",
}
