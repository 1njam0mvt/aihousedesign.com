# Workbench data for the Virtual Tour page (/features/image-to-video).
# Pure data (dicts/tuples/strings), no site imports, no side effects.
# Parent merges WORKBENCH / PAGE_ADDITIONS / ALIASES_ADD / COMPARISON_ADD /
# MENU_FIXES / IMAGES_NEEDED into core/site_sections.py.
#
# The panel does NOT generate video itself: it drives the existing
# _room_animation.html editor below it (the real, working editor from the
# site's code) through the panel controls — sync/upload-to/trigger-click.
# Transition/Drone tabs sync the editor's mode select; transition and
# drone chips sync its transition/motion selects; the panel upload feeds
# the editor's starting-photo input; Play/Record trigger the editor's own
# buttons. The editor's buttons start disabled until a photo is chosen;
# the panel upload enables them. Background music is NOT offered: the
# editor has no music, and the preview is silent (the FAQ says so).
#
# Honest multi-room framing: one tour per room. Playing the room tours
# in order gives a tour of the whole house; the site does not chain
# rooms into a single file. Do not claim otherwise.
INTERIOR_BEFORE = "img/features/interior-design-before-1200.webp"
INTERIOR_AFTER = "img/features/interior-design-after-1200.webp"

WORKBENCH = {
    "/features/image-to-video": {
        "hero_title": "Animate your room into a virtual tour",
        "hero_lead": (
            "Take two photos of a room — empty and furnished, or before and "
            "after — and turn them into a short video. Pick a transition or a "
            "camera motion, play the preview, then record and download it."
        ),
        "hero_image": "img/tools/interior-living-room-tour.jpg",
        "hero_alt": (
            "Furnished living room with a blue velvet sofa, palm plant and round coffee table"
        ),
        "hero_section_image": "img/tools/interior-living-room-tv.jpg",
        "hero_section_alt": "Living room with a television",
        "badges": ["Free to try", "No signup", "HD export"],
        "panel_title": "Make a room video",
        "tabs": [("transition", "Transition"), ("drone", "Drone")],
        # Clicking a tab also sets the editor's animation-mode select.
        "tab_sync": {
            "transition": ("[data-room-mode]", "transition"),
            "drone": ("[data-room-mode]", "drone"),
        },
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. This is the starting frame of your tour; the editor below uses it as the first photo.",
        },
        # The upload feeds the editor's starting-photo input.
        "upload_to": "[data-room-before]",
        "groups": [
            {"id": "transition-type", "label": "Transition type",
             "options": [
                 {"label": "Gravity Drop", "sync": "drop"},
                 {"label": "Bounce", "sync": "bounce"},
                 {"label": "Explosive", "sync": "wipe"},
                 {"label": "Light Sweep", "sync": "light"},
                 {"label": "Morphing", "sync": "iris"},
                 {"label": "Classic", "sync": "fade"},
                 {"label": "Workers Timelapse", "sync": "cut"},
             ],
             "default": "Gravity Drop",
             "sync_select": "[data-room-transition]",
             "tab": "transition"},
            {"id": "drone-motion", "label": "Camera motion",
             "options": [
                 {"label": "Zoom In", "sync": "push"},
                 {"label": "Zoom Out", "sync": "pull"},
                 {"label": "Move Up", "sync": "move-up"},
                 {"label": "Move Down", "sync": "move-down"},
                 {"label": "Crab Left", "sync": "pan-left"},
                 {"label": "Crab Right", "sync": "pan"},
                 {"label": "Zoom In & Pan", "sync": "push-right"},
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
             "tab": "drone"},
        ],
        # First option of each select is the editor's own default, so the
        # panel and the editor agree before anything is changed.
        "selects": [
            {"id": "aspect", "label": "Aspect ratio",
             "options": ["16:9", "9:16"],
             "sync_select": "[data-room-framing]",
             "sync_values": {"16:9": "wide", "9:16": "portrait"}},
            {"id": "duration", "label": "Duration",
             "options": ["8s", "6s", "4s"],
             "sync_select": "[data-room-duration]",
             "sync_values": {"8s": "8", "6s": "6", "4s": "4"}},
            {"id": "resolution", "label": "Resolution",
             "options": ["720p", "1080p"],
             "sync_select": "[data-room-quality]",
             "sync_values": {"720p": "720", "1080p": "1080"}},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": None,
        # No photo form on this page: the panel drives the editor below.
        "photo_preset": None,
        "trigger_buttons": [
            {"label": "Play preview", "target": "[data-room-preview]", "primary": True},
            {"label": "Record and download", "target": "[data-room-download]", "primary": False},
        ],
        "slider": None,
        "media": {"kind": "tour-editor"},
        "capabilities": {
            "title": "Create stunning AI virtual tours in seconds",
            "eyebrow": "AI VIRTUAL TOURS",
            "headline": "Create stunning AI virtual <span class=\"cap-red\">tours</span> in seconds",
            "items": [
                ("Seamless image transitions",
                 "Pick how one photo gives way to the next — a drop, a bounce, a light sweep or a simple crossfade — and the motion stays smooth from the first frame to the last."),
                ("Professional motion effects",
                 "A slow zoom or a gentle pan makes a still photo feel like a camera moving through the room. Drone mode does camera motion only, with no transition at all."),
                ("Dynamic room transformations",
                 "Show a room empty and then furnished, or before and after a change, in one short clip. One tour covers one room; play the room tours in order for a tour of the whole house."),
            ],
            "row_layout": "media",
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
        },
        "why": {
            "title": "Why make a room video here",
            "items": [
                ("Free, no account",
                 "Make a tour without signing up or paying. The panel above works on the example photos right now."),
                ("Your photos stay yours",
                 "The video is made in your browser from the photos you choose. Nothing is uploaded to make it."),
                ("One room at a time",
                 "Each tour is one room, which keeps it short and honest. A whole-house tour is the room tours played in order."),
                ("Day and night in one clip",
                 "Switch on the timelapse and the light in the room shifts as the tour plays, so buyers see the room in both lights."),
                ("HD export",
                 "Record the preview and download it as a video file at 720p or 1080p, ready to share or put on a listing."),
                ("Part of the whole house",
                 "When a room's tour works, the same room is already in the floor plan and the 3D model — one brief, three views."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photos",
                 "Choose a starting photo and, for a transition, a final photo of the same room from the same viewpoint. Or press Use the example photos to try it first."),
                ("Choose a transition or a camera motion",
                 "Pick one of the seven transitions, or switch to the Drone tab for camera motion only. Set the aspect, duration and resolution."),
                ("Play, record and download",
                 "Press Play preview to watch the tour, then Record and download to save it as a video file."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Furnish an empty room photo and see how it could look.",
                 "img/tools/interior-living-room-glass-table.jpg", "/features/interior-design"),
                ("AI Room Cleaner",
                 "Clear the furniture out of a room photo and see the empty space first.",
                 "img/tools/interior-bathroom-remodel.jpg", "/features/declutter-empty-room"),
                ("AI Virtual Staging",
                 "Stage a vacant room for a listing, with the original photo kept alongside.",
                 "img/tools/interior-bathroom-wood-panels.jpg", "/features/virtual-staging"),
            ],
        },
        "faq": [
            ("What is a virtual tour video?",
             "A short video made from two photos of the same room. The video moves between them with a transition or a camera motion, so a still photo feels like a walkthrough."),
            ("Do I need two photos?",
             "For a transition, yes: a starting photo and a final photo of the same room from the same viewpoint. For Drone mode, one photo is enough — the camera moves across it."),
            ("How long is a tour?",
             "Four, six or eight seconds. Eight seconds is the default and suits a single room; shorter clips suit a feed or a listing carousel."),
            ("Does the preview have sound or music?",
             "No. The preview is silent, and the downloaded video has no music track. Add music in your video editor if you want it."),
            ("Can I make one tour of the whole house?",
             "Not as a single file. Each tour covers one room. Make one tour per room and play them in order — that is the whole-house tour."),
            ("Is it really free?",
             "Yes. There is no signup, no account and no payment. The video is made in your browser from the photos you choose."),
        ],
        "cta": {
            "title": "Ready to create a stunning room tour?",
            "body": "Upload a room photo, pick a transition, and watch the room come alive.",
            "button": "Make a room video",
        },
        "studio_link": None,
    },
}

# Only the action changes: the tool now opens at the panel at the top of
# the page instead of jumping straight to the editor below it.
PAGE_ADDITIONS = {
    "/features/image-to-video": {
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
