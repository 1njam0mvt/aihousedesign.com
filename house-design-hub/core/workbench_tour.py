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
# Tool-switcher items are {label, url, hot, current} (SPEC-2026-12-26,
# Data <-> template contract). HOT only on Image to Video and Real
# Estate 3D Walkthrough. The 9 non-3D items map to the site's real
# feature routes (verified against core/site_sections.py + the
# workbench modules: interior-design, floor-plan-generator,
# virtual-staging, floor-plan-creator, material-color-swap — the
# canonical slug behind the /features/paint-color-visualizer alias —
# exterior-design, room-planner, garden-landscape-design, which serves
# both Garden and Landscape Design AI).
TOOL_SWITCHER_3D = [
    {"label": "Image to Video", "url": "/features/image-to-video", "hot": True, "current": False},
    {"label": "AI 3D Model Generator", "url": "/features/3d-model-generator", "hot": False, "current": False},
    {"label": "3D Showroom", "url": "/features/3d-showroom", "hot": False, "current": False},
    {"label": "Room Perspective Changer", "url": "/features/room-perspective-changer", "hot": False, "current": False},
    {"label": "Virtual Staging AI", "url": "/features/virtual-staging", "hot": False, "current": False},
    {"label": "Real Estate 3D Walkthrough", "url": "/features/3d-video-walkthrough", "hot": True, "current": False},
]
# Page 1 (/features/image-to-video) uses the 15-item list, in the
# spec's exact order.
TOOL_SWITCHER_ALL = [
    {"label": "AI Room Design", "url": "/features/interior-design", "hot": False, "current": False},
    {"label": "AI Floor Plan Generator", "url": "/features/floor-plan-generator", "hot": False, "current": False},
    {"label": "Virtual Staging AI", "url": "/features/virtual-staging", "hot": False, "current": False},
    {"label": "AI Floor Plan Creator", "url": "/features/floor-plan-creator", "hot": False, "current": False},
    {"label": "Paint Color Visualizer", "url": "/features/material-color-swap", "hot": False, "current": False},
    {"label": "Exterior Design AI", "url": "/features/exterior-design", "hot": False, "current": False},
    {"label": "Image to Video", "url": "/features/image-to-video", "hot": True, "current": False},
    {"label": "AI 3D Model Generator", "url": "/features/3d-model-generator", "hot": False, "current": False},
    {"label": "3D Showroom", "url": "/features/3d-showroom", "hot": False, "current": False},
    {"label": "Room Perspective Changer", "url": "/features/room-perspective-changer", "hot": False, "current": False},
    {"label": "Real Estate 3D Walkthrough", "url": "/features/3d-video-walkthrough", "hot": True, "current": False},
    {"label": "AI Floor Planner", "url": "/features/room-planner", "hot": False, "current": False},
    {"label": "Garden Design AI", "url": "/features/garden-landscape-design", "hot": False, "current": False},
    {"label": "Landscape Design AI", "url": "/features/garden-landscape-design", "hot": False, "current": False},
    {"label": "Interior Design AI", "url": "/features/interior-design", "hot": False, "current": False},
]


def _with_current(items, current_url):
    """Tool-switcher list with `current` set on the page using it."""
    return [
        {"label": item["label"], "url": item["url"], "hot": item["hot"],
         "current": item["url"] == current_url}
        for item in items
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
        "hero_second_button": ("How It Works", "#how-it-works"),
        # Gold result pill (Dec 2026, restored 20:54 IST): the competitor
        # shows the pill AND the "AI-Generated Result" label — the 20:28
        # removal was wrong; the pill is part of the process.
        "result_pill": "AI-Generated Result",
        # Preview column headline (Dec 2026, crawl): ALL BLACK — no red
        # span (SPEC-2026-12-26 section 1).
        "preview_headline": "Animate Your Room into a Virtual Tour",
        "preview_lead": (
            "Turn room photos into virtual tour videos with walkthrough "
            "and furniture animation effects"
        ),
        "badges": ["Free Trial", "AI Powered", "Professional Quality"],
        # No panel title (Dec 2026, visual check): the competitor has no
        # title above the controls; the template only renders one when
        # panel_title is set. Red selected states (Dec 2026, visual
        # check G-A): tabs / tiles / pills / toggles / sliders use red,
        # not green, on this page.
        "red_selected": True,
        "tool_switcher": _with_current(TOOL_SWITCHER_ALL, "/features/image-to-video"),
        # "View All Tools ›" goes to the site's tools/features directory.
        "tool_switcher_view_all": "/features",
        "tabs": [("transition", "Transition"), ("drone", "Drone")],
        # Two mode tabs only (SPEC-2026-12-26 section 1): the old
        # "image-to-video" tab and its duplicate tile group are gone.
        # Default: Transition.
        "default_tab": "transition",
        # The Before/After cards and the Template/Custom toggle live in
        # the Transition tab, not the first tab.
        "before_after_tab": "transition",
        "template_custom_tab": "transition",
        # Clicking a tab also sets the editor's animation-mode select.
        "tab_sync": {
            "transition": ("[data-room-mode]", "transition"),
            "drone": ("[data-room-mode]", "drone"),
        },
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. This is the starting frame of your tour; the editor below uses it as the first photo.",
            # show_on_feature (Dec 2026): the competitor shows the
            # "Upload a room photo" strip at the top of the Transition
            # tab on the feature page too — exempt it from the G4 gate
            # (site_section.html), like the Drone tab's upload card.
            "show_on_feature": True,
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
            # Transition tiles (SPEC-2026-12-26 section 1): all seven
            # share the FURNISHED fireplace room image (IMG-09) — the
            # competitor's tiles show the furnished room, not the empty
            # room. Exact casing: "Light sweep", "Workers timelapse".
            {"id": "transition-type", "label": "Transition type",
             "tiles": True,
             "options": [
                 {"label": "Gravity Drop", "sync": "drop", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Gravity Drop transition preview", "video": "video/3d/transition-gravity-drop.mp4", "poster": "img/3d/poster-transition-gravity-drop.webp"},
                 {"label": "Bounce", "sync": "bounce", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Bounce transition preview", "video": "video/3d/transition-bounce.mp4", "poster": "img/3d/poster-transition-bounce.webp"},
                 {"label": "Explosive", "sync": "wipe", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Explosive transition preview", "video": "video/3d/transition-explosive.mp4", "poster": "img/3d/poster-transition-explosive.webp"},
                 {"label": "Light sweep", "sync": "light", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Light sweep transition preview", "video": "video/3d/transition-light-sweep.mp4", "poster": "img/3d/poster-transition-light-sweep.webp"},
                 {"label": "Morphing", "sync": "iris", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Morphing transition preview", "video": "video/3d/transition-morphing.mp4", "poster": "img/3d/poster-transition-morphing.webp"},
                 {"label": "Classic", "sync": "fade", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Classic transition preview", "video": "video/3d/transition-classic.mp4", "poster": "img/3d/poster-transition-classic.webp"},
                 {"label": "Workers timelapse", "sync": "cut", "image": "img/3d/living-room-fireplace-furnished.png", "alt": "Furnished living room, Workers timelapse transition preview", "video": "video/3d/transition-workers-timelapse.mp4", "poster": "img/3d/poster-transition-workers-timelapse.webp"},
             ],
             "default": "Gravity Drop",
             "sync_select": "[data-room-transition]",
             "tab": "transition"},
            # Drone tab upload card (Dec 2026, crawl): the file feeds the
            # editor's starting-photo input, like the main upload strip.
            # show_on_feature: the competitor shows this card on the
            # feature page too, so the template's G4 gate (which hides
            # editor-feeding uploads from feature pages) must not hide
            # it — the visual check caught it missing (Dec 2026).
            {"id": "drone-upload", "kind": "upload", "label": "Upload Room Image",
             "accept": "image/jpeg,image/png,image/webp,application/pdf,.pdf",
             "accept_hint": "Images and PDF • Max 50MB",
             "upload_to": "[data-room-before]",
             "show_on_feature": True,
             "tab": "drone"},
            {"id": "drone-motion", "label": "Motion",
             "tiles": True,
             "options": [
                 {"label": "Zoom in", "sync": "push", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom in camera motion preview", "video": "video/3d/drone-zoom-in.mp4", "poster": "img/3d/poster-drone-zoom-in.webp"},
                 {"label": "Zoom out", "sync": "pull", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom out camera motion preview", "video": "video/3d/drone-zoom-out.mp4", "poster": "img/3d/poster-drone-zoom-out.webp"},
                 {"label": "Move up", "sync": "move-up", "image": "img/3d/drone-villa-still.webp", "alt": "Move up camera motion preview", "video": "video/3d/drone-move-up.mp4", "poster": "img/3d/poster-drone-move-up.webp"},
                 {"label": "Move down", "sync": "move-down", "image": "img/3d/drone-villa-still.webp", "alt": "Move down camera motion preview", "video": "video/3d/drone-move-down.mp4", "poster": "img/3d/poster-drone-move-down.webp"},
                 {"label": "Crab left shot", "sync": "pan-left", "image": "img/3d/drone-villa-still.webp", "alt": "Crab left shot camera motion preview", "video": "video/3d/drone-crab-left.mp4", "poster": "img/3d/poster-drone-crab-left.webp"},
                 {"label": "Crab right shot", "sync": "pan", "image": "img/3d/drone-villa-still.webp", "alt": "Crab right shot camera motion preview", "video": "video/3d/drone-crab-right.mp4", "poster": "img/3d/poster-drone-crab-right.webp"},
                 {"label": "Zoom In & Pan Left", "sync": "push-left", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom In & Pan Left camera motion preview", "video": "video/3d/drone-zoom-in-pan-left.mp4", "poster": "img/3d/poster-drone-zoom-in-pan-left.webp"},
                 {"label": "Zoom In & Pan Right", "sync": "push-right", "image": "img/3d/drone-villa-still.webp", "alt": "Zoom In & Pan Right camera motion preview", "video": "video/3d/drone-zoom-in-pan-right.mp4", "poster": "img/3d/poster-drone-zoom-in-pan-right.webp"},
             ],
             "default": "Zoom in",
             "sync_select": "[data-room-motion]",
             "tab": "drone"},
            # Shared controls (SPEC-2026-12-26 section 1, corrected Dec
            # 2026 by the 18:40 IST screenshots): Aspect / Resolution /
            # Music / Timelapse / Duration are ALWAYS visible on every
            # tab and mode — Duration shows on Transition Template too.
            # The old hide-on-Transition-Template rule was inferred from
            # a cropped screenshot and is WRONG; the visual check
            # (Dec 2026) caught Duration hidden there. Aspect is 16:9 /
            # 9:16 only (no 1:1); Duration is radios 4s / 6s / 8s,
            # default 4s. The old 4s/8s/10s <select> with "Choose
            # duration" is deleted. Background Music (off by default)
            # unmutes the looping hero preview video, which has real
            # music.
            {"id": "aspect", "kind": "pills", "label": "Aspect Ratio",
             "pair": "ar",
             "options": [{"value": "16:9", "label": "16:9"},
                         {"value": "9:16", "label": "9:16"}],
             "default": "16:9",
             "sync_select": "[data-room-framing]",
             "sync_values": {"16:9": "wide", "9:16": "portrait"},
             "shared": True},
            {"id": "resolution", "kind": "pills", "label": "Resolution",
             "pair": "ar",
             "options": [{"value": "720P", "label": "720P"},
                         {"value": "1080P", "label": "1080P"}],
             "default": "720P",
             "sync_select": "[data-room-quality]",
             "sync_values": {"720P": "720", "1080P": "1080"},
             "shared": True},
            {"id": "music", "kind": "switch", "label": "Background Music",
             "default": False, "control": "music-toggle", "shared": True},
            {"id": "timelapse", "kind": "switch", "label": "Timelapse day/night",
             "default": False, "sync_select": "[data-room-day-night]",
             "shared": True},
            {"id": "duration", "kind": "radio", "label": "Duration",
             "options": [{"value": "4", "label": "4s"},
                         {"value": "6", "label": "6s"},
                         {"value": "8", "label": "8s"}],
             "default": "4",
             "sync_select": "[data-room-duration]",
             "shared": True},
        ],
        "modal": None,
        # Example images for the "Choose an Image" modal (Dec 2026,
        # 21:20 IST): the modal only renders when this list is set —
        # it was None, so the modal never appeared on this page and the
        # upload strip fell back to the raw native picker. Eight of OUR
        # room photos from img/3d (all live in public/static): the
        # fireplace pair first, then six more rooms. No sign-in, no
        # Designs tab data — the modal's Designs tab is the empty
        # "No designs yet" state with a Choose File button.
        "example_images": [
            ("img/3d/living-room-fireplace-empty.png",
             "Empty living room with fireplace", "Example room 1"),
            ("img/3d/living-room-fireplace-furnished.png",
             "Furnished living room with fireplace", "Example room 2"),
            ("img/3d/bedroom-living-combo.png",
             "Bedroom and living room combined", "Example room 3"),
            ("img/3d/dining-room-navy-chairs.png",
             "Dining room with navy chairs", "Example room 4"),
            ("img/3d/living-dining-grand-classical.png",
             "Grand classical living and dining room", "Example room 5"),
            ("img/3d/living-room-white-sectional.png",
             "Living room with white sectional sofa", "Example room 6"),
            ("img/3d/kitchen-all-white-marble-island.png",
             "All-white kitchen with marble island", "Example room 7"),
            ("img/3d/living-room-beige-sofa-tv.png",
             "Living room with beige sofa and TV", "Example room 8"),
        ],
        "prompt_template": None,
        # No photo form on this page: the panel drives the hero preview
        # (Generate plays the selected animation there) and the editor
        # on the studio page. The Record button lived here only to
        # trigger the editor's Record control, which is not on this
        # page — the studio page has its own Record button.
        "photo_preset": None,
        "trigger_buttons": [
            {"label": "Generate ✦", "target": "[data-room-preview]", "primary": True},
        ],
        "slider": None,
        "media": {"kind": "tour-editor"},
        "capabilities": {
            "title": "Powerful AI Animation Modes for Every Scenario",
            "headline": "Powerful AI <span class=\"cap-red\">Animation</span> Modes for Every Scenario",
            "lead": (
                "Create stunning room tour videos, before-and-after staging "
                "animations, and multi-room virtual property tours with "
                "flexible AI-powered tools"
            ),
            "items": [
                ("Room Tour Animation",
                 "Transform any static room photo into an immersive virtual tour video. Our AI analyzes depth, perspective, and spatial relationships to generate smooth, professional camera movements that make viewers feel like they're actually walking through the space."),
                ("Staging Transformation",
                 "Create captivating before-and-after animations that show empty spaces transforming into beautifully furnished rooms. Perfect for real estate agents, interior designers, and property developers who want to showcase the potential of any space."),
                ("Multi-Room Virtual Tours",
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
            "icons": ["palette", "lightning", "magic-wand"],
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
            "title": "Why Choose Our AI Room Tour Generator",
            "lead": (
                "Create professional virtual home tours and animated staging "
                "presentations with cutting-edge AI technology"
            ),
            "items": [
                ("AI Virtual Tour Creation",
                 "Transform any room photo into a professional virtual tour "
                 "video with cinematic camera movements and smooth "
                 "transitions."),
                ("Smart Motion Effects",
                 "Choose from 8 different camera motions including zoom, "
                 "pan, and crab shots to create engaging room walkthroughs."),
                ("Staging Transformation",
                 "Animate the transition from empty rooms to fully staged "
                 "spaces with stunning visual effects like bounce, "
                 "morphing, and light sweep."),
                ("Instant Generation",
                 "Create professional home tour videos in seconds. No video "
                 "editing skills or expensive software required."),
                ("Custom Animations",
                 "Use custom prompts to create unique transition effects "
                 "that match your creative vision and brand style."),
                ("HD Video Export",
                 "Download your AI-generated virtual tours in high "
                 "definition quality, ready for social media or client "
                 "presentations."),
            ],
        },
        "steps": {
            "title": "How to Create AI Virtual Tours Online",
            "lead": (
                "Generate professional home tour videos and room walkthrough "
                "animations in 4 simple steps"
            ),
            "items": [
                ("Upload Your Images",
                 "Upload a single room photo for virtual tour, or two images "
                 "(before & after) for staging transformation."),
                ("Choose Animation Style",
                 "Select from camera motion types like zoom, pan, crab shots, "
                 "or transition effects like bounce, morphing, and light "
                 "sweep."),
                ("Generate & Download",
                 "Our AI quickly transforms your images into a virtual tour "
                 "or animated staging video. Download your HD video ready "
                 "for social media, client presentations, or property "
                 "listings."),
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
            ("What is Image to Video Animation?",
             "A tool that turns room photos into short virtual tour videos. "
             "Upload one photo for a camera move, or two photos of the same "
             "room for a transition that reveals the before-and-after change."),
            ("How long does it take to generate an animated video?",
             "Seconds. Pick a transition or a camera motion and press "
             "Generate — the preview plays right away in your browser, with "
             "no render queue and no account."),
            ("What image formats are supported?",
             "JPG, PNG and WebP photos, up to 50MB. The editor works in your "
             "browser, so the original photos stay on your device."),
            ("Can I add music to my animated videos?",
             "Switch on Background Music and the looping preview plays with "
             "music. The clip you record from the editor is silent — add "
             "music in your video editor if you want it."),
            ("What animation styles are available?",
             "Seven transitions — Gravity Drop, Bounce, Explosive, Light "
             "sweep, Morphing, Classic and Workers timelapse — plus eight "
             "drone camera motions, from a slow zoom in to a crab shot "
             "across the room."),
            ("Can I use the animated videos for commercial purposes?",
             "Yes. The videos are made from your own room photos, so you "
             "can use them in listings, on social media and in client "
             "presentations."),
            ("What is the maximum video length?",
             "Videos are 4, 6 or 8 seconds long — pick the length with the "
             "Duration control. That is the right length for a single room "
             "tour; play the room tours in order for a tour of the whole "
             "house."),
            ("Do I need video editing experience?",
             "No. Upload a photo, pick an effect, press Generate. No video "
             "editing skills and no account needed."),
        ],
        "cta": {
            "title": "Ready to Bring Your Room Designs to Life?",
            "primary": {"label": "Start Creating Now", "url": "#tool-panel"},
            "secondary": {"label": "Contact Expert", "url": "/contact"},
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
