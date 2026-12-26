# Workbench data for the Virtual Tour page (/features/image-to-video).
# Pure data (dicts/tuples/strings), no site imports, no side effects.
# Parent merges WORKBENCH / PAGE_ADDITIONS / ALIASES_ADD / COMPARISON_ADD /
# MENU_FIXES / IMAGES_NEEDED into core/site_sections.py.
#
# The panel does NOT generate video itself, and on the feature page
# it no longer drives the editor below it: the editor lives on
# /image-to-video only (Dec 2026, G4). Generate plays the selected
# transition / drone animation in the hero preview (tools-v1.js, G1);
# the panel upload and the Before/After Change buttons feed the
# editor, so they render on the studio page only (site_section.html
# gates them on room_animation). Transition/Drone tabs switch the
# preview mode; transition and drone tiles carry their own video +
# poster (G6) so hovering one swaps the hero preview to that clip.
# Background Music unmutes the looping hero preview video (the
# animate-your-room clip, which has real music). The editor's own
# canvas preview and recording stay silent.
#
# Honest multi-room framing: one tour per room. Playing the room tours
# in order gives a tour of the whole house; the site does not chain
# rooms into a single file. Do not claim otherwise.
INTERIOR_BEFORE = "img/features/interior-design-before-1200.webp"
INTERIOR_AFTER = "img/features/interior-design-after-1200.webp"

# Dec 2026, 3D & Visualization: mirrors TOOL_SWITCHER_3D in
# core/workbench_3d.py (this file stays import-free, per its header).
TOOL_SWITCHER_3D = [
    ("Image to Video", "/features/image-to-video"),
    ("3D Model Generator", "/features/3d-model-generator"),
    ("3D Showroom", "/features/3d-showroom"),
    ("Room Perspective Changer", "/features/room-perspective-changer"),
    ("Virtual Staging AI", "/features/virtual-staging"),
    ("Real Estate 3D Walkthrough", "/features/3d-video-walkthrough"),
]
WORKBENCH = {
    "/features/image-to-video": {
        "hero_title": "Create Stunning AI Virtual <span class=\"cap-red\">Tours</span> in Seconds",
        "page_title": "Image to Video",
        "hero_lead": (
            "Transform your room photos into captivating virtual tour videos "
            "with AI. Generate professional home walkthroughs, animated room "
            "tours, and dynamic staging presentations online - no video "
            "editing skills required."
        ),
        "hero_image": "img/tools/interior-living-room-tour.jpg",
        "hero_alt": (
            "Furnished living room with a blue velvet sofa, palm plant and round coffee table"
        ),
        "hero_video": "video/3d/animate-your-room.mp4",
        "hero_video_poster": "img/3d/poster-animate-your-room.webp",
        "hero_video_alt": "Animated room tour preview video",
        "hero_section_image": "img/tools/interior-living-room-tv.jpg",
        "hero_section_alt": "Living room with a television",
        # Hero loop (Dec 2026, crawl): the fireplace room cycling
        # furnished states beside the H1 — the same animate-your-room
        # clip as the preview, muted, no controls.
        "hero_section_video": "video/3d/animate-your-room.mp4",
        "hero_section_video_poster": "img/3d/poster-animate-your-room.webp",
        "hero_section_video_alt": "Animated loop of the fireplace room cycling through furnished states",
        "hero_primary_button": "Create Virtual Tour Free <span class=\"arr-r\" aria-hidden=\"true\">→</span>",
        "hero_primary_red": True,
        # Preview column headline (Dec 2026, crawl): the preview plays
        # the proper video; the headline is the benefit line, not the H1.
        "preview_headline": "Animate Your Room into a Virtual <span class=\"cap-red\">Tour</span>",
        "preview_lead": (
            "Turn two room images into a smooth animation that reveals "
            "your before-and-after design transformation."
        ),
        "badges": ["Free Trial", "AI Powered", "Professional Quality"],
        "panel_title": "Make a room video",
        "tool_switcher": TOOL_SWITCHER_3D,
        "tabs": [("image-to-video", "Image to Video"), ("transition", "Transition"), ("drone", "Drone")],
        # Crawl (Dec 2026): three mode tabs, Drone is the default on load.
        "default_tab": "drone",
        # The Before/After cards and the Template/Custom toggle live in
        # the Transition tab, not the first tab.
        "before_after_tab": "transition",
        "template_custom_tab": "transition",
        # Clicking a tab also sets the editor's animation-mode select.
        # The Image to Video tab animates one photo with the transition
        # effects, so it sets the same transition mode as the Transition tab.
        "tab_sync": {
            "image-to-video": ("[data-room-mode]", "transition"),
            "transition": ("[data-room-mode]", "transition"),
            "drone": ("[data-room-mode]", "drone"),
        },
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. This is the starting frame of your tour; the editor below uses it as the first photo.",
        },
        # The upload feeds the editor's starting-photo input.
        "upload_to": "[data-room-before]",
        # The site's ONE true before/after pair (IMG-33 -> IMG-09): the
        # same fireplace living room, same viewpoint, empty then
        # furnished. Never fake a pair from different rooms.
        "before_after": {
            "before": {"image": "img/3d/living-room-fireplace-empty.png",
                       "alt": "Empty living room with fireplace",
                       "label": "Image Before",
                       "change_target": "[data-room-before]"},
            "after": {"image": "img/3d/living-room-fireplace-furnished.png",
                      "alt": "Same living room furnished",
                      "label": "Image After",
                      "change_target": "[data-room-after]"},
        },
        "template_custom": True,
        "groups": [
            # Image to Video tab (Dec 2026, crawl): one photo, animated
            # with the seven transition effects. Same tiles as the
            # Transition tab, without the Before/After cards or the
            # Template/Custom toggle.
            {"id": "image-to-video-transition", "label": "Animation",
             "tiles": True,
             "options": [
                 {"label": "Gravity Drop", "sync": "drop", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Gravity Drop transition preview", "video": "video/3d/transition-gravity-drop.mp4", "poster": "img/3d/poster-transition-gravity-drop.webp"},
                 {"label": "Bounce", "sync": "bounce", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Bounce transition preview", "video": "video/3d/transition-bounce.mp4", "poster": "img/3d/poster-transition-bounce.webp"},
                 {"label": "Explosive", "sync": "wipe", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Explosive transition preview", "video": "video/3d/transition-explosive.mp4", "poster": "img/3d/poster-transition-explosive.webp"},
                 {"label": "Light Sweep", "sync": "light", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Light Sweep transition preview", "video": "video/3d/transition-light-sweep.mp4", "poster": "img/3d/poster-transition-light-sweep.webp"},
                 {"label": "Morphing", "sync": "iris", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Morphing transition preview", "video": "video/3d/transition-morphing.mp4", "poster": "img/3d/poster-transition-morphing.webp"},
                 {"label": "Classic", "sync": "fade", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Classic transition preview", "video": "video/3d/transition-classic.mp4", "poster": "img/3d/poster-transition-classic.webp"},
                 {"label": "Workers Timelapse", "sync": "cut", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Workers Timelapse transition preview", "video": "video/3d/transition-workers-timelapse.mp4", "poster": "img/3d/poster-transition-workers-timelapse.webp"},
             ],
             "default": "Gravity Drop",
             "sync_select": "[data-room-transition]",
             "tab": "image-to-video"},
            {"id": "transition-type", "label": "Transition type",
             "tiles": True,
             "options": [
                 {"label": "Gravity Drop", "sync": "drop", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Gravity Drop transition preview", "video": "video/3d/transition-gravity-drop.mp4", "poster": "img/3d/poster-transition-gravity-drop.webp"},
                 {"label": "Bounce", "sync": "bounce", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Bounce transition preview", "video": "video/3d/transition-bounce.mp4", "poster": "img/3d/poster-transition-bounce.webp"},
                 {"label": "Explosive", "sync": "wipe", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Explosive transition preview", "video": "video/3d/transition-explosive.mp4", "poster": "img/3d/poster-transition-explosive.webp"},
                 {"label": "Light Sweep", "sync": "light", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Light Sweep transition preview", "video": "video/3d/transition-light-sweep.mp4", "poster": "img/3d/poster-transition-light-sweep.webp"},
                 {"label": "Morphing", "sync": "iris", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Morphing transition preview", "video": "video/3d/transition-morphing.mp4", "poster": "img/3d/poster-transition-morphing.webp"},
                 {"label": "Classic", "sync": "fade", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Classic transition preview", "video": "video/3d/transition-classic.mp4", "poster": "img/3d/poster-transition-classic.webp"},
                 {"label": "Workers Timelapse", "sync": "cut", "image": "img/3d/transition-empty-room.webp", "alt": "Empty room, Workers Timelapse transition preview", "video": "video/3d/transition-workers-timelapse.mp4", "poster": "img/3d/poster-transition-workers-timelapse.webp"},
             ],
             "default": "Gravity Drop",
             "sync_select": "[data-room-transition]",
             "tab": "transition"},
            # Drone tab upload card (Dec 2026, crawl): the file feeds the
            # editor's starting-photo input, like the main upload strip.
            {"id": "drone-upload", "kind": "upload", "label": "Upload Room Image",
             "accept": "image/jpeg,image/png,image/webp,application/pdf,.pdf",
             "accept_hint": "Images and PDF • Max 50MB",
             "upload_to": "[data-room-before]",
             "tab": "drone"},
            {"id": "drone-motion", "label": "Camera motion",
             "tiles": True,
             "options": [
                 {"label": "Zoom In", "sync": "push", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom In camera motion preview", "video": "video/3d/drone-zoom-in.mp4", "poster": "img/3d/poster-drone-zoom-in.webp"},
                 {"label": "Zoom Out", "sync": "pull", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom Out camera motion preview", "video": "video/3d/drone-zoom-out.mp4", "poster": "img/3d/poster-drone-zoom-out.webp"},
                 {"label": "Move up", "sync": "move-up", "image": "img/3d/drone-villa-still.webp", "alt": "Move up camera motion preview", "video": "video/3d/drone-move-up.mp4", "poster": "img/3d/poster-drone-move-up.webp"},
                 {"label": "Move down", "sync": "move-down", "image": "img/3d/drone-villa-still.webp", "alt": "Move down camera motion preview", "video": "video/3d/drone-move-down.mp4", "poster": "img/3d/poster-drone-move-down.webp"},
                 {"label": "Crab left shot", "sync": "pan-left", "image": "img/3d/drone-villa-still.webp", "alt": "Crab left shot camera motion preview", "video": "video/3d/drone-crab-left.mp4", "poster": "img/3d/poster-drone-crab-left.webp"},
                 {"label": "Crab right shot", "sync": "pan", "image": "img/3d/drone-villa-still.webp", "alt": "Crab right shot camera motion preview", "video": "video/3d/drone-crab-right.mp4", "poster": "img/3d/poster-drone-crab-right.webp"},
                 {"label": "Zoom In & Pan Left", "sync": "push-left", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom In & Pan Left camera motion preview", "video": "video/3d/drone-zoom-in-pan-left.mp4", "poster": "img/3d/poster-drone-zoom-in-pan-left.webp"},
                 {"label": "Zoom In & Pan Right", "sync": "push-right", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom In & Pan Right camera motion preview", "video": "video/3d/drone-zoom-in-pan-right.mp4", "poster": "img/3d/poster-drone-zoom-in-pan-right.webp"},
             ],
             "default": "Zoom In",
             "sync_select": "[data-room-motion]",
             "tab": "drone"},
            {"id": "timelapse", "label": "Timelapse (day and night)",
             "options": [
                 {"label": "Off", "sync": "false"},
                 {"label": "On", "sync": "true"},
             ],
             "default": "Off",
             "sync_select": "[data-room-day-night]",
             "shared": True},
        ],
        # Background music (off by default): unmutes the looping hero
        # preview video, which has real music. No prompt_text — this
        # toggle is not part of any composed prompt.
        "toggles": [
            {"label": "Background music", "control": "music-toggle", "default": False, "shared": True},
        ],
        # First option of each select is the editor's own default, so the
        # panel and the editor agree before anything is changed.
        "selects": [
            {"id": "aspect", "label": "Aspect ratio",
             "options": ["16:9", "9:16", "1:1"],
             "sync_select": "[data-room-framing]",
             "sync_values": {"16:9": "wide", "9:16": "portrait", "1:1": "square"}},
            # Crawl (Dec 2026): Duration is 4s / 8s / 10s and none is
            # pre-selected — the placeholder stays until a length is picked.
            {"id": "duration", "label": "Duration",
             "options": ["4s", "8s", "10s"],
             "no_default": True,
             "placeholder": "Choose duration",
             "sync_select": "[data-room-duration]",
             "sync_values": {"8s": "8", "4s": "4", "10s": "10"},
             "shared": True},
            {"id": "resolution", "label": "Resolution",
             "options": ["720P", "1080P"],
             "sync_select": "[data-room-quality]",
             "sync_values": {"720P": "720", "1080P": "1080"},
             "shared": True},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": None,
        # No photo form on this page: the panel drives the hero preview
        # (Generate plays the selected animation there) and the editor
        # on the studio page. The Record button lived here only to
        # trigger the editor's Record control, which is not on this
        # page — the studio page has its own Record button.
        "photo_preset": None,
        "trigger_buttons": [
            {"label": "Generate", "target": "[data-room-preview]", "primary": True},
        ],
        "slider": None,
        "result_pill": "AI-Generated Result",
        "media": {"kind": "tour-editor"},
        "capabilities": {
            "title": "Powerful Animation Modes",
            "headline": "Powerful <span class=\"cap-red\">Animation</span> Modes",
            "lead": (
                "Create stunning room tour videos, before-and-after staging "
                "animations, and multi-room virtual property tours with "
                "flexible AI-powered tools"
            ),
            "items": [
                ("Room Tour",
                 "Transform any static room photo into an immersive virtual tour video. Our AI analyzes depth, perspective, and spatial relationships to generate smooth, professional camera movements that make viewers feel like they're actually walking through the space."),
                ("Home Staging Animation",
                 "Create captivating before-and-after animations that show empty spaces transforming into beautifully furnished rooms. Perfect for real estate agents, interior designers, and property developers who want to showcase the potential of any space."),
                ("Multi-Room Showcase",
                 "Combine multiple room animations into a seamless property tour video. Upload photos of different rooms and let the AI stitch them together with smooth transitions, creating a comprehensive virtual tour that guides viewers through the entire property."),
            ],
            "bullets": [
                [
                    "Zoom in/out effects – draw attention to key features and architectural details",
                    "Pan left/right movements – showcase the full width and layout of any room",
                    "Vertical tilt animations – reveal high ceilings, lighting fixtures, and floor details",
                    "Crab shot transitions – professional lateral tracking shots for a cinematic feel",
                    "Combined motion effects – mix multiple camera movements for dynamic tours",
                ],
                [
                    "Bounce furniture entrance – playful, engaging animations that grab attention",
                    "Explosive reveal effect – dramatic furniture appearance for maximum impact",
                    "Light sweep transitions – elegant, professional reveal animations",
                    "Smooth morphing animation – seamless transformation between before and after",
                    "Workers timelapse simulation – realistic renovation or setup visualization",
                    "Custom prompt control – define your own unique transition style",
                ],
                [
                    "Seamless room-to-room transitions – smooth flow between different spaces",
                    "Customizable tour sequence – arrange rooms in any order you prefer",
                    "Transition effects library – choose from fade, slide, zoom, and more",
                    "Background music integration – add ambient audio for a professional feel",
                    "Branded intro/outro – include your logo and contact information",
                    "Export in multiple formats – MP4, WebM, and GIF for different platforms",
                ],
            ],
            "icons": ["palette", "sparkle", "scan"],
            "row_layout": "media",
            # One real photo per row (Dec 2026, crawl): row 1 the white
            # kitchen — all-white cabinets, marble island, three pendants
            # (IMG-35); row 2 the bright bedroom with the wood-slat
            # headboard wall (IMG-02); row 3 the grand double-height
            # hall with the blue velvet sofa and crystal chandelier
            # (IMG-23). All three are 16:9, matching aspects. None is
            # the hero or a main-slider image.
            "images": [
                ("img/3d/kitchen-all-white-marble-island.png",
                 "All-white modern kitchen with a marble island and three pendant lights",
                 ""),
                ("img/3d/bedroom-wood-slat-wall.png",
                 "Bright bedroom with a wood-slat headboard wall and white bedding",
                 ""),
                ("img/3d/living-room-grand-double-height.png",
                 "Grand double-height hall with a blue velvet sofa and crystal chandelier",
                 ""),
            ],
        },
        "why": {
            "title": "Why Choose Our Animation Tool?",
            "items": [
                ("Instant Animation",
                 "Your tour plays in the browser as soon as your photos are loaded — no render queue, no waiting for an export."),
                ("Realistic Motion Effects",
                 "Furniture drops, bounces and sweeps into place with motion that looks like a camera move, not a slideshow."),
                ("Camera Movement Options",
                 "Zoom, pan, tilt and crab shots — pick the camera move that suits the room, or let a transition do the work."),
                ("Music & Timelapse",
                 "Switch on background music for the preview and the day-and-night timelapse to show the room in both lights."),
                ("High-Quality Output",
                 "Record the preview and download it at 720p or 1080p, ready to share or put on a listing."),
                ("Easy to Use",
                 "Upload a photo, pick an effect, press play. No video editing skills and no account needed."),
            ],
        },
        "steps": {
            "title": "How to Create a Room Tour Animation?",
            "lead": (
                "Generate professional home tour videos and room walkthrough "
                "animations in 4 simple steps"
            ),
            "items": [
                ("Upload Your Room Images",
                 "Choose a starting photo and, for a transition, a final photo of the same room from the same viewpoint — or use the example photos to try it first."),
                ("Choose Your Animation Style",
                 "Pick one of the seven transitions, or switch to the Drone tab for camera motion only, then set the aspect, duration and resolution."),
                ("Generate & Download",
                 "Press Play preview to watch the tour, then Record and download to save it as a video file."),
            ],
        },
        "explore": {
            "title": "Explore AI Tools for Every Room in Your Home",
            "cards": [
                ("AI Room Design",
                 "Furnish an empty room photo and see how it could look.",
                 "img/3d/living-room-beige-sofa-tv.png", "/features/interior-design"),
                ("Floor Plan Generator",
                 "Generate a measured floor plan from your plot size, rooms and floors.",
                 "img/collections/20x30-house-design.webp", "/features/floor-plan-generator"),
                ("Home Design AI",
                 "Design a whole house with AI — plans, 3D models and room concepts in one place.",
                 "img/3d/living-room-high-angle-curved-sofas.png", "/features/ai-house-design"),
                ("Floor Planner",
                 "Draw and arrange rooms in 3D, then walk through the plan.",
                 "img/collections/2-bhk-house-design.webp", "/features/room-planner"),
            ],
        },
        "faq": [
            ("What is the Room Tour Animation Tool?",
             "A tool that turns room photos into short virtual tour videos. Upload one photo for a camera move, or two photos of the same room for a transition that reveals the before-and-after change."),
            ("How do I create a room tour animation?",
             "Upload a room photo, pick a transition or a camera motion, set the aspect, duration and resolution, then press Play preview — and Record and download to save the video."),
            ("What are the different animation styles?",
             "Seven transitions — Gravity Drop, Bounce, Explosive, Light Sweep, Morphing, Classic and Workers Timelapse — plus eight drone camera motions, from a slow zoom in to a crab shot across the room."),
            ("Can I animate outdoor spaces?",
             "Yes — upload a photo of a garden, patio or exterior and pick a camera motion. The transitions work best on two photos of the same space taken from the same viewpoint."),
            ("What image formats are supported?",
             "JPG, PNG and WebP photos, up to 50MB. The editor works in your browser, so the original photos stay on your device."),
            ("Can I add music to my animation?",
             "Switch on Background music and the looping preview plays with music. The clip you record from the editor is silent — add music in your video editor if you want it."),
            ("What is the Timelapse day/night feature?",
             "A switch that shifts the light in the room as the tour plays, so buyers see the space in daylight and at night in one clip."),
            ("What resolution and aspect ratio should I choose?",
             "Landscape 16:9 suits presentations and listings; portrait 9:16 suits reels and feeds; square 1:1 suits a grid post. Export at 720p for a quick share or 1080p for the sharpest result."),
        ],
        "cta": {
            "title": "Ready to Bring Your Room Designs to Life?",
            "body": "Upload a room photo, pick a transition, and watch the room come alive.",
            "button": "Create Your Animation",
        },
        "studio_link": None,
    },
}

# Only the action changes: the tool now opens at the panel at the top of
# the page instead of jumping straight to the editor below it.
PAGE_ADDITIONS = {
    "/features/image-to-video": {
        "title": "Image to Video",
        "action": ("Create a virtual tour", "#tool-panel"),
    },
}

ALIASES_ADD = {}
COMPARISON_ADD = {}
MENU_FIXES = []
SOLUTIONS_ADD = {}
HOMEPAGE_NOTES = []
EXTRAS_MAP = []
IMAGES_NEEDED = []
