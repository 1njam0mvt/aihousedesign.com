"""Reference notes and worked examples for the public Studio tools."""

GUIDES = {
    "image-to-video": {
        "steps": (
            ("Capture matching views", "Place the camera where the room's openings are visible. For a transition, take both photos at the same height and keep the lens and framing fixed."),
            ("Choose motion and framing", "Use a small push-in for a fireplace or seating group. A horizontal pan gives a wider room context. Switch to a portrait preview before exporting a short reel, since the image will be cropped."),
            ("Review the export", "Play the clip all the way through. Check the first and last frames for unwanted crops. Download the video and reopen it from History to verify the saved file."),
        ),
        "example": "For a furnished rental listing, put the actual photograph first and a labelled staging concept second. Use a six-second crossfade and include the unedited listing image alongside the video.",
        "table": (("Single image", "Slow camera move", "The crop changes while the scene stays fixed."),
                  ("Two images", "Furnishing comparison", "The transition shows a second photograph or design concept.")),
        "faq": (("Does it create a walkable room?", "The video moves across two-dimensional images. For a rotateable house model, use the 3D Studio."),
                ("What stays private?", "The browser decodes your photos and records the preview locally. History saves the exported file in this browser.")),
    },
    "ai-3d-model-generator": {
        "steps": (
            ("Write a house brief", "Enter the plot width and depth in feet, room count, facing and number of floors. Compare the reported dimensions before reviewing any detail."),
            ("Check the massing", "Rotate the concept and inspect the relative heights and stacked floor footprints. Open the floor plan for room names and dimensions."),
            ("Export the geometry", "Download the GLB and import it into your model viewer. The coordinates are in metres. Use the export as an early massing reference."),
        ),
        "example": "Generate a 30 by 40 ft home with three bedrooms and two floors. Generate a single-storey option from the same brief and compare the reported plot dimensions and building heights.",
        "table": (("Studio massing", "House geometry from measured rooms", "GLB export and rotation"),
                  ("Existing 3D Builder", "Roof, boundary and furniture studies", "Interactive customization and presentation exports")),
        "faq": (("What geometry is in the GLB?", "It contains room volumes from the generated floor plan or wall volumes extruded from an uploaded overhead drawing."),
                ("Is Hunyuan3D available?", "The workspace uses the house plan engine and straight-line tracing for overhead drawings. Perspective photos require a separate reconstruction workflow.")),
    },
    "home-addition-visualizer": {
        "steps": (
            ("Photograph the connection", "Take a level photo of the wall where the addition would join. Record the existing roof height and show the relevant windows, doors and ground level."),
            ("Describe a single option", "Choose an addition type and position. Include the approximate dimensions and the features to preserve, such as the roof pitch or access path."),
            ("Compare visual changes", "Use the comparison control to check where the added volume meets the existing house. Prepare the preferred concept and measured plan for professional review."),
        ),
        "example": "For a covered porch, describe the width along the facade and the depth from the door. Keep the threshold visible and compare two options with the same support locations before changing the finish.",
        "table": (("Room extension", "Compare the wall opening and ground-level connection", "Check structure, drainage and openings"),
                  ("Added storey", "Compare roof silhouette and overall height", "Check existing foundations and planning limits"),
                  ("Garage or porch", "Compare the route from driveway to entry", "Check turning and door clearances")),
        "faq": (("Do concepts confirm structural feasibility?", "Use the preview to discuss appearance. A qualified professional should verify structure, permissions and drainage."),
                ("Can I upload a PDF?", "The photo workflow accepts JPEG, PNG and WebP. Use a rendered image of the relevant view when you have a drawing.")),
    },
    "ai-furniture-generator": {
        "steps": (
            ("Measure the space", "Record the largest available width and depth. Measure delivery openings and the clearance needed for drawers, recliners and doors."),
            ("Choose a brief", "Use a preset to start a sofa, dining table or chair concept. Add dimensions and materials to the prompt. Upload the actual room for a staging workflow."),
            ("Check fit separately", "Compare the visual output with the source photograph. Draw the actual product footprint in Plan Studio and check the space around it before ordering."),
        ),
        "example": "Compare a 1.8 m sofa with a 2.1 m sofa for the same room. The shorter choice frees 30 cm of wall length. Check where that extra space helps before selecting upholstery.",
        "table": (("Object concept", "Describe a furniture piece", "Useful for visual style exploration"),
                  ("Room staging", "Start from your photo", "Useful for comparing placement and appearance"),
                  ("Measured layout", "Draw the product footprint", "Useful for checking actual fit")),
        "faq": (("Does the visual match a retailer's listing?", "The image is a concept. Confirm the real dimensions, materials, price and availability with the retailer."),
                ("Should listing staging be labelled?", "Yes. Keep the unedited photo and clearly identify the edited version as virtual staging.")),
    },
    "image-to-dxf": {
        "steps": (
            ("Prepare the raster", "Crop the image to the full drawing and align the dark wall lines with its edges. For a PDF, put the intended drawing on the first page. Avoid perspective distortion and include a dimension you can verify."),
            ("Set full image width", "Enter the real width represented by the entire cropped image. If the image is 1,000 pixels wide and a known 5 m wall spans 500 pixels, the full image represents 10 m."),
            ("Trace and check", "Compare the source and vector preview. Download DXF or DWG and measure the same wall in CAD. Manually review angled walls, labels and open boundaries."),
        ),
        "example": "For a scanned sketch with an L-shaped kitchen, trace the horizontal and vertical walls and then add service points manually in Plan Studio. Save the original scan with the corrected CAD drawing.",
        "table": (("Clean digital plan", "Dark straight edges", "Compare trace density and scale"),
                  ("Hand-drawn plan", "Variable line weights", "Clean stray marks before tracing"),
                  ("Photo of a paper plan", "Perspective distortion", "Photograph square-on or use a scan")),
        "faq": (("Does it recognize all architectural symbols?", "The converter detects straight dark-line runs. Doors, text and other details require manual review."),
                ("Which units are used?", "The user sets the full image width in metres. The Studio DXF declares metre units and the preview is measured in metres.")),
    },
    "floor-plan-generator": {
        "steps": (
            ("Set the project brief", "Enter the width and depth of the whole plot, number of bedrooms, facing and floor count. Choose a rectangular or L-shaped footprint. Compare the reported built area to see how the inset affects the available room space."),
            ("Read the plan room by room", "Compare the entrance-to-kitchen route, bedroom privacy and where stairs land. Turn on dimensions when reviewing scale and choose the unit your reviewer uses."),
            ("Continue with measured drawing", "Compare a second option without changing the plot brief. Use Plan Studio to trace and revise measured linework or open the 3D Studio for a simple spatial view."),
        ),
        "example": "Start with a 30 by 40 ft east-facing three-bedroom brief. Compare one and two floors, then record how the stairs and common rooms affect privacy and circulation.",
        "table": (("Homeowner", "Compare room arrangements", "Check daily routes and accessibility"),
                  ("Architect", "Review the concept brief", "Confirm dimensions and regulatory constraints"),
                  ("Interior designer", "Plan around fixed openings", "Measure before selecting furniture")),
        "faq": (("Can I use the download as construction drawings?", "The download is a concept. Have the site, structure, services and requirements verified before construction."),
                ("Does the unit selector change the geometry?", "The drawing uses the same measured rooms. The unit selector changes how the dimensions are displayed.")),
    },
}
