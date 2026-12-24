# aihousesdesign.com

Rebuilt site for the new repo — deploy this tree on Vercel (the site owner
deploys it himself after review). Nothing here has been pushed to the old
repo (`1njam0mvt/aihousedesign.com`); that repo is untouched.

## Base

- Source: the site zip supplied by the owner, 2026-12-24 (308 files).
- Base commit on the old repo: `44821ffa` ("Integrate setup guide updates
  and complete Studio workflows", 2026-12-16).
- This rebuild changes only the five sections below. Sitemap, robots, SEO
  playbook and existing images are unchanged, except where a section
  genuinely needed a corrected image (backyard hero, home-addition hero).

## What was rebuilt (2026-12-24)

Five sections, matched one by one against home-design.ai (crawled
2026-12-24) and merged into the site's existing Features pages at the same
URLs, under the same header menu, in the site's own theme (white `#fff`,
ink `#1A1A1A`, green `#235d42` / `#2D8A5E`). No dummy or placeholder
content; no credit pricing (the site is free, no login, no signup);
Generate wires to the site's existing Pollinations photo workflow and says
so honestly when it is unavailable.

- **Interior Design** — 12 workbench pages: `/features/interior-design`
  (Design/Edit tabs, 12 room types, 8 styles, example modal), room design,
  kitchen, bathroom, bedroom, decor, window, flooring, ceiling, wall,
  declutter/room cleaner (slider reversed, furnished → empty), and a new
  `/features/tools/cabinet-design` (4 cabinet types, 8 styles, door style,
  6 colours, 6-card idea grid). Sliders use the site's own true same-room
  interior pair; the cabinet slider is one kitchen photo with a labelled
  finish-preview tint (no true cabinet pair exists).
- **Exterior & Landscape** — rebuilt in place at their old 404 URLs:
  `/features/tools/exterior-renovator` (true exterior pair slider),
  `/features/landscaping`, `/features/tools/garden-design`, plus backyard
  (new real backyard hero photo — the old hero was the same timber house
  as home-addition) and home-addition (new construction hero). Menu labels
  now point at these rebuilt pages.
- **3D & Visualizations** — new `/features/3d-model-generator` (Text /
  Image / Sketch to 3D, links to the working `/ai-3d-model-generator`
  studio tool), floor plan to 3D, room planner, virtual staging (true
  interior pair slider; the furnishing video below it is a valid 8 s
  WebM — the earlier "0:00/buffering" was `preload="none"`, not a broken
  file), 3D video walkthrough (six-stage Courtyard House film, valid
  18 s MP4), and `/features/image-to-video` — its panel drives the
  site's existing room-animation editor (7 transitions, drone motions,
  day/night timelapse, 4/6/8 s, 720p/1080p, Play/Record). One tour covers
  one room; playing the room tours in order is the whole-house tour.
- **All Tools** — `/ai-studio` (71 tools) verified: every card links to a
  real live page. 36 competitor extra tools placed, none dropped: 14 on
  existing pages, 16 as 301 aliases to real equivalents, 6 as new plain
  guide pages (fence, pool, driveway, lighting plan, home organization,
  dining room), 1 alias + a related link on the Real Estate Agents
  solution page. No new solution role invented.
- **Floor Plans** — new `/features/floor-plan-creator`; the menu link
  "AI floor plan generator" now points at the real working studio tool
  (`/floor-plan-generator`); floor plan editor, sketch to floor plan,
  image to CAD (studio link `/image-to-dxf`), AI House Design flagship.
  Four free-to-use dimensioned plan images (Wikimedia Commons, see
  below) added as example images on the creator/generator pages.

Dead links fixed: the December 24 crawl found 17 dead Features entries +
Real Estate solution (18 × 404). After this rebuild the URL audit finds
**0 × 404** across 243 URLs; the dead URLs are either real pages now or
301 aliases to the right live page. Footer: 84 links audited, 0 dead.
Homepage: the "Design every room inside" cards now link to the six room
tool pages, and a new "Design the outside too" strip links roof, fence,
pool, driveway, garden and backyard. Homeowner stories stays empty on
purpose — no testimonials exist, and none were invented.

## Files changed (vs base 44821ffa)

Modified (6):

- `house-design-hub/app.py` — workbench context for `section_page`
  (hero/title override, photo mode + prompt substitution from the panel
  pickers, `comparison=None` on workbench pages, `kind="video"` for the
  tour page so the editor's mode/day-night controls render, FAQ ld from
  the workbench FAQ).
- `house-design-hub/core/site_sections.py` — merge hook at end of file:
  defensive imports of the six `workbench_*.py` modules, merges
  `WORKBENCH` / `PAGE_ADDITIONS` / `ALIASES_ADD` / `COMPARISON_ADD` /
  `MENU_FIXES`, adds `FEATURE_ROWS` rows (so new pages appear in
  `/ai-studio`) and new paths to `PUBLIC_PATHS` (aliases stay out of the
  sitemap), applies `SOLUTIONS_ADD` related links.
- `house-design-hub/core/real_photos.py` — room cards link to their tool
  pages (`tool` key added; designer prompts kept in the data).
- `house-design-hub/static/js/studio-images.js` — one-line fix: the
  submit button is now `button[type="submit"]`, so a panel with other
  buttons (room-type modal trigger) still disables the right one.
- `house-design-hub/templates/index.html` — room cards link to tool
  pages; new "Design the outside too" section (6 cards).
- `house-design-hub/templates/site_section.html` — workbench block:
  tool panel (tabs, option pickers, upload, mode select, prompt textarea,
  Generate form wired to the photo workflow, worked-example reveal),
  before/after slider, Capabilities (3), Why Choose (6), How It Works
  (3 steps), Explore cards, workbench FAQ (6), Try Now CTA band; header
  button and FAQ ld follow the workbench.

New (9 + 16 images):

- `house-design-hub/core/workbench_interior.py` — Section 1 (12 pages).
- `house-design-hub/core/workbench_exterior.py` — Section 2 (5 pages).
- `house-design-hub/core/workbench_3d.py` — Section 3 (5 pages).
- `house-design-hub/core/workbench_floorplans.py` — Section 5 (6 pages).
- `house-design-hub/core/workbench_extras.py` — competitor extras
  (6 new guide pages, 16 aliases, `EXTRAS_MAP`, `HOMEPAGE_NOTES`).
- `house-design-hub/core/workbench_tour.py` — `/features/image-to-video`
  panel driving the existing animation editor.
- `house-design-hub/static/css/tools-v1.css` — workbench styles, scoped
  under `.tool-page` (green/white/black only).
- `house-design-hub/static/js/tools-v1.js` — option pickers, tabs,
  before/after drag slider (eased), modals, tour-canvas helpers, prompt
  composition from pickers, control sync to the animation editor.
- `house-design-hub/static/img/tools/` (16 images) — 10 Pexels photos
  from the Dec 23 demo build (sources in
  `~/workspace/ai-house-design/video-sections-build/demo-repo/README.md`):
  cabinet walk-in closet, modern-house golden hour, empty/furnished
  living rooms, hardwood room, kitchen, bathroom, bedroom, wide
  panoramic; 2 Pexels photos (backyard wooden deck, Curtis Adams;
  garden patio seating, Đan Thy Nguyễn Mai); 4 Wikimedia Commons
  dimensioned plans (2 BHK bungalow, CC BY-SA 4.0 Jithurad4539;
  3-bedroom coloured, CC BY-SA 4.0 S2dgent; 35×30 CAD plan, CC0
  Er. Ayush Tomar; duplex 1,395 sq ft, CC BY-SA 4.0 SmartVilla —
  authors credited in the example alt text on the page).

## Verification (2026-12-24, Flask test client, no live browser)

- URL audit (243 URLs: menu destinations, all PAGES/HUBS/ALIASES, all
  `/ai-studio` cards, flagships, the crawl's 404 list): **0 × 404**,
  0 errors; the rest are 200 or intended 301s.
- All 29 workbench pages + 6 new guide pages render 200 with the tool
  panel; every explore-card href, page action, related link and studio
  link resolves 200/301; every referenced image exists on disk;
  `node --check` passes on both JS files.
- No lorem / TODO / placeholder content (the only "placeholder" string in
  rendered pages is the header search box's HTML `placeholder`
  attribute, which predates this rebuild). No prices, testimonials,
  reviews or stats invented; the only stat used is the published
  catalogue count (7,968 designs).
- Videos verified with ffprobe: `interior-furnishing-example.webm`
  (VP9, 960×540, 8 s) and `courtyard-construction.mp4` (H.264,
  1120×630, 18 s) are both valid.
- **Not verified here (needs a live browser):** dragging the sliders and
  playing/recording a tour in a real browser, and console errors on
  render. The parent agent should do a live-browser pass before the
  owner deploys.

## Rollback

To revert: check out base commit `44821ffa` from the old repo
(`1njam0mvt/aihousedesign.com`, main) — this rebuild touches only the
files listed above, so restoring those six modified files and deleting
the nine new files + `static/img/tools/` returns the tree to base.

## Fix round v2 (2026-12-24, after the Vercel deploy)

The owner deployed v1 on Vercel (house-design-hub.vercel.app) and rejected
the look: every section was split half content / half empty white space
(the 760 px article column left ~40% of the screen blank), a green slider
bar sat under the before/after image, and builder-note sentences leaked
onto the live pages. v2 rebuilds the feature-page template to the
competitor's workbench layout (same structure, colours still the site's
own green/white/black): compact centred title row, then a narrow left
control panel (320 px, Generate pinned at its bottom) beside a large
filled preview box on the right holding the before/after transition;
sections below the workbench are full width. Changes vs v1:

- `templates/site_section.html` — workbench at the top of the page (no
  big text hero on tool pages); preview column with Preview/History tabs
  and the slider (or the page's large preview photo) inside it; the
  visible range track under the slider is gone (divider drags by the
  on-image circular handle or arrow keys); the slider-note caption and
  the "Your photo, or the site's example" caption are gone; breadcrumbs
  removed; Generate is no longer disabled and the "temporarily
  unavailable" notice is gone — the button submits the Pollinations
  workflow and shows its real result or error. The comparison figure on
  non-workbench pages is the same drag slider now (its hidden range
  input is gone too). Article is full width (`.tool-doc`).
- `static/css/tools-v1.css` — v2 layout rules (`.tool-doc`, `.wb-head`,
  `.wb-grid`, `.wb-controls`, `.wb-submit`, `.wb-preview-col`,
  `.wb-preview-tabs`, preview fill rules), Before/After pills moved to
  the bottom corners like the competitor's.
- `static/js/tools-v1.js` — slider keyboard support, no range sync, the
  dead fake-preview Generate handler removed, Preview/History toggle,
  upload status copy fixed ("Photo loaded. Choose your options, then
  press Generate.").
- `static/js/section-directory.js` — comparison range wiring removed
  (the input it drove no longer exists).
- `static/css/studio-workspace.css` — blank band above the /ai-studio
  heading removed (shell top padding + H1 top margin).
- `templates/_photo_workflow.html` — "temporarily unavailable" notice
  removed.
- Breadcrumbs removed from `templates/design.html`,
  `design_resources.html`, `faq.html`, `guides.html`, `landing.html`,
  `methodology.html`, `statistics.html`, `topic.html` (and
  `site_section.html`): no `class="crumbs"` remains anywhere.
- `core/workbench_*.py` (all six modules) — every leaked builder-note
  sentence deleted from visible copy (slider title/lead/note keys and
  hero_caption keys removed; "Why is there no before-and-after slider"
  FAQs replaced with genuine tool FAQs; upload hints rewritten);
  every workbench page now has its own distinct primary photo — 144
  distinct images across the 29 pages, 0 explore-card duplicates, no
  photo used twice (the one exception: the true interior pair is shared
  forward by interior-design and reversed by declutter-empty-room, as
  instructed). Sliders kept only where a true same-scene pair exists
  (interior, declutter reversed, cabinet same-photo wood tint,
  exterior); 7 sliders that paired different rooms were removed and
  those pages show a large preview photo instead. No competitor photo
  was copied; all new photos are Pexels / Wikimedia / WordPress CC0,
  recorded in `house-design-hub/docs/PHOTO-SOURCES.md`. 66 new JPGs in
  `static/img/tools/` (7 from the 20-image pack + 59 new Pexels
  lookalikes).

Verification (v2, Flask test client + node): 250 URLs, 212 × 200,
38 × 301, **0 × 404**, 0 errors; 0 banned-phrase hits, 0 breadcrumb
hits, 0 slider range inputs, 0 disabled Generate buttons on workbench
pages, all 29 workbench pages render the `wb-grid`, 0 missing static
files; footer 72 distinct internal links, 0 dead; `node --check`
passes on tools-v1.js, section-directory.js and studio-images.js.
**Still not verified (needs a live browser):** dragging the sliders,
playing/recording a tour, and console errors on render — the parent
agent should do a live-browser pass after the Vercel deploy.
**Deploy note:** Generate calls the site's Pollinations endpoint, which
needs `POLLINATIONS_API_KEY` set in the Vercel project's environment
variables; without it the button attempts the workflow and shows the
server's "unavailable until a free-tier server key is configured"
error. Set the key on Vercel (the Render setting does not carry over).

## Fix round v3 (2026-12-24 — owner's own photos, Interior Design only)

The owner sent six of his own images for the Interior Design section
and asked for them to be applied to that section only. The competitor's
interior-design-ai page uses exactly six image slots, and these six
fill them — nothing on any other section changed. Mapping (also in
`house-design-hub/docs/PHOTO-SOURCES.md`, section D):

- Workbench Preview before/after pair (the centrepiece slider):
  `user-interior-before.webp` (his empty minimalist living room) as
  Before, `user-interior-after.webp` (the same room furnished,
  mid-century modern) as After — a true same-room pair, same viewpoint.
  The slider, the hero image and the example-image modal on
  /features/interior-design now use this pair instead of the previous
  example pair.
- Furnished result visual: `user-interior-cream.webp` (cream living
  room) as the figure above the Capabilities cards.
- Room-analysis visual: `user-room-scan.webp` (living room with the
  room-scan overlay: measurements, light, furniture dimensions) as the
  figure below the Capabilities cards — the visual for the "Reads your
  room first" capability.
- Design Style chooser: his two 3×3 grids cropped into 18 tiles
  (384×288 each, `user-style-01.webp` … `user-style-18.webp`) shown as
  the "Living-room styles to try" grid on the interior-design page.
  The collage files themselves are not shipped.

No image is used twice on the site: every owner file appears only on
/features/interior-design. The previous example pair
(`img/features/interior-design-before/after-1200.webp`) stays in the
tree and is still used by the declutter page, the tour page and the
finish preview (its one remaining reference on the interior page is
the finish-preview tool's example image). No competitor photo was
copied; no prices, reviews, stats or testimonials invented. Template
gains: optional section figures in Capabilities (above and below the
cards) and a styles grid — both render only when the page data
provides them, so no other page changes.

Verification (v3, Flask test client + node, script /tmp/ahd-audit-v3.py):
2,401 URLs crawled (sitemap + internal links), 2,399 × 200, 1 × 301,
**0 × 404**; the single 503 is /design-challenges/, which the code
renders deliberately as "unavailable" (pre-existing, untouched). 0
banned-phrase hits, 0 breadcrumb hits, 0 slider range inputs (the only
range input left is the finish-preview "Colour strength" tool control),
0 disabled Generate buttons; 300 static references, 0 missing; all 18
style tiles and both section figures render on the interior page; the
slider references the owner's pair; footer 72 links, 0 dead; `node
--check` passes on tools-v1.js, section-directory.js and
studio-images.js; CSS braces balanced. **Still not verified (needs a
live browser):** dragging the sliders, playing/recording a tour, and
console errors on render. **Deploy note (unchanged):** Generate needs
`POLLINATIONS_API_KEY` set in the Vercel project's environment
variables.

## Cabinet section (2026-12-24 — owner's own photos, AI Cabinet Design only)

The owner sent fourteen of his own images in two batches for the AI
Cabinet Design section only (`/features/tools/cabinet-design`), and
asked for them to be applied to that section. Mapping (also in
`house-design-hub/docs/PHOTO-SOURCES.md`, section E):

- Centrepiece slider (workbench preview box): his white bathroom
  vanity as Before, the SAME vanity in natural wood as After — a true
  finish-change pair, which is exactly what this tool does. The old
  same-photo wood tint is gone.
- Three more true pairs below the workbench, each its own slider
  (rendered from the `extra_sliders` list in
  `core/workbench_interior.py` — append a dict there to add another
  pair, no template change needed): dated oak kitchen → renovated
  kitchen; oak vanity → white vanity with marble top; wire-shelved
  closet → built-in white-and-wood wardrobes.
- Idea grid: seven cards, all owner photos — modern kitchen, bathroom
  vanity (the slider's after image, on purpose), walk-in closet,
  farmhouse kitchen, built-in fireplace storage, dark-wood kitchen,
  cream-and-oak kitchen. The grid is a plain data list: append a card
  to add another idea.
- The example-image modal now offers the two first-batch pairs.

No owner file appears on any page other than the cabinet page. The
previous stock cabinet images stay in the tree (used by other pages)
but no longer appear on the cabinet page. No competitor photo was
copied; no prices, reviews, stats or testimonials invented.

**Watermark note (superseded — see the final note at the end of this
file):** every one of the fourteen owner images carries a small white
four-point sparkle mark in the bottom-right corner. The files were
shipped as supplied; nothing was cropped or retouched. If the owner
wants the mark gone, the clean fix is a fresh export of the image
without it, or a small bottom-right crop in a later round.

Verification (Flask test client + node, script /tmp/ahd-audit-cabinet.py):
2,401 URLs crawled, 2,399 × 200, 1 × 301, **0 × 404**; the single 503
is /design-challenges/ (pre-existing, deliberate). 0 banned-phrase
hits, 0 breadcrumb hits, 0 slider range inputs, 0 disabled Generate
buttons; 305 static references, 0 missing; cabinet page renders the
workbench grid with 4 sliders (1 centrepiece + 3 extra), 7 explore
cards, all 14 owner files, and none of the old cabinet images. The
Interior Design page is untouched by this round. **Still not verified
(needs a live browser after the Vercel redeploy):** dragging the four
sliders, playing/recording a tour, and console errors on render.
**Deploy note (unchanged):** Generate needs `POLLINATIONS_API_KEY`
set in the Vercel project's environment variables.

### Cabinet section, batch 3 (2026-12-24 — eight more owner photos, 22 total)

Eight more owner images arrived for the same section. Two more true
pairs were appended to `USER_CABINET_EXTRA_SLIDERS` (no template
change needed): the same fireplace wall bare, then built-in white
bookshelves and cabinets around it; and the same laundry room with
bare wire shelves, then built-in white-and-wood mudroom cabinets with
a bench and shoe cubbies. Four more idea cards were appended to the
explore grid: white kitchen with an island, white marble vanity, white
walk-in closet with an island, and built-in bookshelves by a lit
fireplace (a different room from the fireplace-wall pair). The page
now has 6 sliders (1 centrepiece + 5 extra) and 11 idea cards, all
owner photos. Verification (Flask test client, script
/tmp/ahd-audit-cabinet.py): 2,401 URLs, 2,399 × 200, 1 × 301, **0 ×
404**; 0 banned phrases, 0 breadcrumbs, 0 slider range inputs, 0
disabled Generate buttons; 313 static references, 0 missing; no
cabinet file on any other page; Interior Design page untouched. The
watermark note above is superseded by the final-spec note at the end
of this file: the mark has since been removed with a cleaner (see
below).

### Cabinet section, final spec + watermark cleaning (2026-12-24 — 22 images, FINAL)

The owner confirmed 22 images is final for Cabinet Design and six
verified pairs is enough (no need for eight pairs). Final-spec
changes (from his target screenshot of the competitor's AI Cabinet
Design page, layout/structure only): the main workbench slider is
now the bathroom vanity oak → white (images 11+12); the white → wood
vanity pair moved to the first extra slider; the headline is our own
("See new cabinets in your room before you buy"); the hero/share
image is the white vanity; a Model select (Basic, the tool's only
model, free) was added at the panel bottom, above Generate; the
example-image modal now offers the main pair first (11+12, then
1+2). Final count: 6 verified true same-room pairs + 10 single
example images; the 11+12 pair appears nowhere as an extra slider.
The "AI-Generated Result" chip and Template/Custom tabs from the
screenshot were not added: the slider shows the owner's example pair
(not a generated result) and this tool has no template/custom modes.

**Watermark — REMOVED with a cleaner:** all 22 images carried a
small white four-point sparkle mark in the bottom-right corner (the
AI-generation mark, only ~20–30 brightness levels above the
background). The files in the tree are cleaned copies: the mark was
removed with OpenCV `cv2.inpaint` (Navier-Stokes, radius 5) over a
star-shaped mask centred at the mark — canonical centres 1344×756 →
(1224, 636), 1152×864 → (1033, 744) — saved WebP quality 95, same
dimensions. Each cleaned image was verified visually on
before/after corner sheets: the star is gone in all 22, the room is
untouched apart from ~2,520 inpainted pixels per image, with only a
mild softening on five images where the star crossed a textured edge
(modern kitchen plinth, walk-in closet wood door, lit-fireplace
floor, cream-oak chair, white-island cabinet edge). No image failed
the cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

Final verification (Flask test client, script
/tmp/ahd-audit-cabinet.py): 2,401 URLs, 2,399 × 200, 1 × 301, **0 ×
404**; 0 banned phrases, 0 breadcrumbs, 0 slider range inputs, 0
disabled Generate buttons; 313 static references, 0 missing;
centrepiece slider verified oak-before / white-after in that order;
all 22 owner files on the cabinet page only; Interior Design page
untouched. Still not verified (needs a live browser after the Vercel
redeploy): dragging the six sliders and console errors on render.
Generate needs `POLLINATIONS_API_KEY` set in the Vercel project's
environment variables.

### Room Cleaner section (2026-12-24 — owner's own photos, AI Room Cleaner only)

The owner supplied 8 images for the Room Cleaner section on
24 Dec 2026: four verified true same-room pairs, furnished → empty
(the cleaner removes furniture, so the slider direction is reversed
from the interior and cabinet pages). Main workbench slider is the
living room furnished → empty (images 2 → 1, matching his target
screenshot); the other three pairs (sage room 4 → 3, open-plan
kitchen/living 6 → 5, sea-view room 8 → 7) are extra sliders on the
same page. The headline is our own ("See your room empty, before
you redesign it" — not the competitor's "Clear Your Room of All
Furniture"); the hero/share image is the empty living room; the
panel is Upload / Room type / Model (Basic, the tool's only model,
free) with Generate at the bottom, matching the target screenshot's
layout. The "Number of images" select was removed (the screenshot
shows Model only). The example-image modal now offers the main pair
first (furnished + empty living room, then the sage pair). The old
reversed interior pair is gone from this page — it stays in use on
the tour page and the finish preview only. The shared example-modal
copy changed from "These are free-to-use example photos." to
"Example photos." — the interior, cabinet and cleaner modals all
show the owner's own photos now, not stock. The "AI-Generated
Result" chip from the screenshot was not added: the slider shows
the owner's example pair (not a generated result).

**Watermark — REMOVED with a cleaner:** all 8 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method as the cabinet pass: OpenCV
`cv2.inpaint`, Navier-Stokes, radius 5, star-shaped mask, canonical
centre 1344×756 → (1224, 636), WebP quality 95, same dimensions).
The centre was confirmed on a zoomed crop of each image — the star
sits dead-centre on (1224, 636) in all eight — and each cleaned
image was verified visually on before/after corner sheets: the star
is gone in all 8, the room untouched apart from ~2,520 inpainted
pixels per image, with only a mild softening on two images where
the star crossed a textured edge (open-plan wood floor, sea-view
sofa fabric). No image failed the cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

### Furniture Replacement section (2026-12-24 — owner's own photos, AI Furniture Replacement only)

The owner supplied 10 images for the Furniture Replacement section
on 24 Dec 2026: five verified true same-room pairs, old furniture →
new furniture in the same room. Main workbench slider is the living
room old → new (images 2 → 1); the other four pairs (coffered room
3 → 4, fireplace room 5 → 6, bedroom 7 → 8, kitchen white → wood
9 → 10) are extra sliders on the same page. The headline is our own
("Swap the furniture, keep the room"); the hero/share image is the
new living room; the panel is Upload / Room type / Furniture to
replace / Replacement style / Model (Basic, the tool's only model,
free) with Generate at the bottom. The example-image modal offers
the main pair first (old + new living room, then the coffered pair).
Before this build the page was a thin preset generated from the
design-directory label — no workbench, no slider, not in the
Features menu. It is now a proper workbench section at the same URL
(/features/tools/furniture-replacement), added to the Features
mega-menu ("Furniture and staging" group) and to /ai-studio and the
sitemap. The old preset prompt is gone from the page (it still shows
on /ai-studio/tool/furniture-replacement, the studio's preset
workspace, by design — same as the cabinet's preset view).

**Watermark — REMOVED with a cleaner:** all 10 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1152×864 → (1033, 744) — the coffered pair
is 1152×864 — WebP quality 95, same dimensions). The centre was
confirmed on a zoomed crop of each image and each cleaned image was
verified visually on before/after corner sheets: the star is gone
in all 10, the room untouched apart from ~2,520 inpainted pixels
per image, with only a mild softening on six images where the star
crossed a textured edge (living-room TV units, coffered side
tables, fireplace chair leg, bedroom curtain hem, kitchen cabinet
seams). No image failed the cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

**Prompt fixes found while building this section:** the cabinet
prompt showed a literal "{style}" and the cleaner prompt showed
"in this ." / "in this {room}" — both fixed in the same file
(`{style}` → `{cabinet-style}`, `{room}` → `{room-type}`), verified
by the furniture audit (no literal placeholder in any of the three
prompt textareas). The furniture page's own template uses group ids
directly, so it resolves from the start.

### Furniture Generator section (2026-12-24 — owner's own photos, AI Furniture Generator only)

The owner supplied 16 images for the Furniture Generator section
on 24 Dec 2026, in two batches (8 + 8 — the second batch arrived
while the section was being built, and the owner says these are
"for now", so more may follow): exactly one verified true
same-room pair — the empty living room (1) then the SAME room
furnished with burnt-orange sofas (2) — plus 14 single concept
images (blueprint/hologram concept, dark brown and tan leather
chairs, bouclé, sage and beige sofas, brown leather sofa, office
chair, dining chair, Japandi bedroom, smart bed, media console,
oak dining set). Main workbench slider is the empty → furnished
living room (images 1 → 2); the direction is empty → furnished,
because this tool generates furniture into an empty room. The 14
singles sit in a "Furniture concepts to try" gallery below the
workbench — a plain data list (`USER_GENERATOR_CONCEPTS`), so a
later owner image slots in by appending one tuple, no template
change. No count is promised in the page copy. The dark brown and
tan chairs (images 4 and 7) are the same chair design in two
colours — colour variants, never slider-paired. The headline is
our own ("Generate furniture made for your room"); the hero/share
image is the furnished living room; the panel is Upload / Room
type / Piece to generate / Furniture style / Model (Basic, the
tool's only model, free) with Generate at the bottom. The
example-image modal offers the main pair first. Before this build
the page was a thin preset generated from the design-directory
label — a slider and Generate but no workbench, and not linked
from the Features menu (its "Furniture design" menu entry pointed
at the studio page /ai-furniture-generator instead). It is now a
proper workbench section at the same URL
(/features/tools/furniture-generator), the menu entry now resolves
there (the "Furniture design" entry was removed from
`STUDIO_DESTINATIONS` in `core/site_sections.py`; the studio page
is untouched and linked from the workbench's "Open the studio"
button and from /ai-studio), and it stays on /ai-studio and the
sitemap. The old preset prompt is gone from the page (it still
shows on /ai-studio/tool/furniture-generator, the studio's preset
workspace, by design — same as the cabinet's and furniture's
preset views). The gallery tiles carry their own alt text — the
template's styles section used to hard-code "<label> living room"
into every tile's alt, which would have been wrong for chairs and
bedrooms; it now takes an optional third tuple element as the alt
and keeps the old text for the interior page's two-element tiles.

**Watermark — REMOVED with a cleaner:** all 16 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1152×864 → (1033, 744), 1024×1024 →
(904, 904) — the mark sits a fixed ~120 px inset from the
bottom-right corner at every size — WebP quality 95, same
dimensions). The centre was confirmed on a zoomed crop of each
image and each cleaned image was verified visually on
before/after corner sheets: the star is gone in all 16, the room
untouched apart from ~2,520 inpainted pixels per image, with only
a mild softening on seven images where the star crossed a textured
edge (furnished TV unit, blueprint rug, teddy rug, beige rug,
leather coffee table, Japandi tatami, media-console rug). No image
failed the cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

**Prompt-placeholder sweep (24 Dec 2026):** every workbench page's
prompt textarea was checked for a literal `{placeholder}` (see
FURNITURE-GENERATOR-SECTION.md). The generator page's own template
uses group ids directly and resolves from the start. Two older
pages still showed a wart at that point: /features/tools/exterior-renovator rendered a literal
`{mode}` at the end of its prompt ("...keeping the window and door
openings. {mode}." — the page has no mode group; the trailing
fragment should be dropped), and /features/virtual-staging rendered
"Furnish this vacant  for a listing..." — its `{room}` resolved to
an empty string server-side (the page had no room group and no
modal), and the browser would put the literal `{room}` back after
any picker click. **Both were fixed in the Furniture Visualizer
round the same evening (see FURNITURE-VISUALIZER-SECTION.md):**
the exterior prompt's trailing "{mode}." was dropped, and the
virtual-staging Room control was changed from a `<select>` (which
never feeds the prompt — server values come from group defaults
only, and tools-v1.js reads `[data-opt-group]` only) to a room
group with default "Living room", so `{room}` now resolves
server-side and in the browser.

### Furniture Visualizer section (2026-12-24 — owner's own photos, AI Furniture Visualizer only)

The owner supplied 6 images for the Furniture Visualizer section
on 24 Dec 2026: exactly one verified true same-room pair — the
empty living room (1) then the SAME room furnished with a green
sofa, an oval wood coffee table and a tan leather chair (2) — plus
4 single room visuals (green-sofa living room, living room with a
product strip, leather-chair corner, living room with a selection
box around a tan leather chair). Main workbench slider is the
empty → furnished living room (images 1 → 2); the direction is
empty → furnished, because this tool visualizes furniture in an
empty room. The 4 singles sit in a "Furniture looks to try"
gallery below the workbench and as thumbnails in the "Upload
furniture images" box — a plain data list
(`USER_VISUALIZER_EXAMPLES`), so a later owner image slots in by
appending one tuple, no template change. No count is promised in
the page copy. The headline is our own ("See furniture in your
room before you buy it"); the hero/share image is the furnished
living room; the panel follows the competitor screenshot the owner
sent the same day — tool switcher dropdown at the top, Creative /
Precise mode toggle, room-photo upload plus a furniture-images
upload box (up to 6 images), Room type / Furniture to stage /
Furniture style groups, Model (Basic, the tool's only model, free)
with Generate at the bottom — in the site's green/white/black
theme (Generate stays green, not the competitor's red); the
"AI-Generated Result" pill above the preview slider is gold as in
the screenshot. Preview/History tabs sit above the slider. The
example-image modal offers the main pair first. Before this build
the page was a thin preset generated from the design-directory
label ("Stage this room with a sofa and coffee table sized for the
available space") — no workbench, no proper section. It is now a
proper workbench section at the same URL
(/features/tools/furniture-visualizer); the Features menu already
linked there, and it stays on /ai-studio and the sitemap. The old
preset prompt is gone from the page. No studio flagship exists
for this tool (no /ai-furniture-visualizer page), so the workbench
has no studio link — unlike the generator page. The template
gained three conditional, additive pieces for this page only
(`tool_switcher` select, `furniture_upload` box,
`result_pill` above the preview) plus a tiny tools-v1.js handler
for the switcher; no other workbench page renders them. The
Paint Color Visualizer is a separate section
(/features/material-color-swap) — not mixed in here; it is now built
with its own 12 images (see PAINT-COLOR-SECTION.md).

**Watermark — REMOVED with a cleaner:** all 6 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1152×864 → (1033, 744) — the mark sits a
fixed ~120 px inset from the bottom-right corner at every size —
WebP quality 95, same dimensions). The centre was confirmed on a
zoomed crop of each image (red dot dead-centre on the star in all
6) and each cleaned image was verified visually on before/after
corner sheets: the star is gone in all 6, the room untouched apart
from ~2,520 inpainted pixels per image, with only a mild softening
on three images where the star crossed a textured edge (furnished
chair leg, green-sofa rug, product-strip rug). No image failed the
cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

### Paint Color Visualizer section (2026-12-24 — owner's own photos, Paint Color Visualizer only)

The owner supplied 12 images for the Paint Color Visualizer section
on 24 Dec 2026 in two batches (8 + 4), FINAL for this section:
exactly two verified true same-room pairs — the living room +
kitchen, white walls (1) then the SAME room with the main wall sage
green (2), and the vaulted living room, white walls (7) then the SAME
room with pale blue walls (8) — plus 4 single colour-example rooms
(terracotta bedroom, sage living room, dark luxury kitchen, white
living room) and 4 extra vaulted-room colour variants (warm beige,
sage fireplace wall, mint fireplace wall + pink sofa, red sofa +
black railing + striped rug). Main workbench slider is the
white → sage living room + kitchen (images 1 → 2); the direction is
white → coloured, because this tool applies paint to white walls.
The vaulted room is a second slider (7 → 8, white → pale blue) with
the other four variants as a picker strip + swatch row under it — the
shared before (7) is never repeated as five sliders. Image 12 is a
bolder restyle, not pure paint (railing and rug change too), and is
labelled honestly as such. The 4 singles sit in a "More colour ideas
to try" gallery; the six Colour Style tiles in the panel (Ocean
Breeze, Cozy Warmth, Fresh Nature, Urban Minimal, Soft Pastels, Bold
Contrast) each use one of the owner's images — no tile image was
invented. Before this build the page was a thin preset
(/features/material-color-swap rendered 200 as "Material & Colour
Swap", generated from the design-directory "Interior paint" task —
no workbench, no proper section). It is now a proper workbench
section at the same URL; the Features menu already linked there
("Paint color visualizer"), and it stays on /ai-studio and the
sitemap. The old preset copy is gone from the page. No studio
flagship exists for this tool (no /ai-paint-color-visualizer page),
so the workbench has no studio link — unlike the generator page.
The /features/paint-color-visualizer alias already 301s here. The
template gained three conditional, additive pieces for this page
only (image-tile options in the `wb_group` macro for the Colour
Style picker, a `reference_upload` box, and a variants strip +
swatch row under an extra slider) plus a tiny tools-v1.js handler
that swaps the extra slider's After image when a thumbnail or a
swatch dot is picked; no other workbench page renders them. The
gold "AI-Generated Result" pill is shared with the visualizer page;
Generate stays green.

**Watermark — REMOVED with a cleaner:** all 12 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1152×864 → (1033, 744) — the mark sits a
fixed ~120 px inset from the bottom-right corner at every size —
WebP quality 95, same dimensions). The centre was confirmed on a
zoomed crop of each image (red dot dead-centre on the star in all
12) and each cleaned image was verified visually on before/after
corner sheets: the star is gone in all 12, the room untouched apart
from ~2,520 inpainted pixels per image, with only a mild softening
on two images where the star crossed a textured edge (sage living
room side-table edge, white living room rug corner). No image failed
the cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

### Kitchen Design section (2026-12-24 — owner's own photos, Kitchen Design only)

The owner supplied 22 images for the Kitchen Design section on 24
Dec 2026 in three batches (6 kitchens + 6 lightings + 10 elements),
FINAL for this section: exactly one verified true same-room pair —
the old dated oak kitchen (1) then the SAME kitchen renovated white
(2) — plus 4 single kitchens (modern marble-island white, white/grey
U-shaped, dark charcoal, white with gold handles), 6 lighting picker
thumbnails (the same living room in six lightings) and 10 kitchen
elements close-ups (cabinetry, countertop, island, sink, cooktop,
oven, range hood, refrigerator, dishwasher, plants). Main workbench
slider is the old → renovated kitchen (images 1 → 2); the direction
is old → renovated, because this tool remodels a kitchen. The 4
singles sit in a "More kitchen ideas to try" gallery below the
workbench. The lighting images are the Lighting modal thumbnails
only — never kitchen page images, never paired with any kitchen —
and the elements images are the Kitchen Elements modal tiles only.
Before this build the page was already a proper workbench
(/use/ai-kitchen-design rendered 200) but with a generic panel
(Design mode / Design style pills, Model Basic + Advanced, no
slider, no pair, stock hero image) and a thin duplicate preset at
/features/tools/kitchen-design. It is now rebuilt with the owner's
images at the same URL: Material groups (Cabinet Finish,
Countertop, Backsplash, Flooring), Lighting and Kitchen Elements
pickers (modals with Cancel / Confirm, the owner's photos as
thumbnails), an Additional Information box, Model Basic only, and
the gold "AI-Generated Result" pill above the slider. The thin
/features/tools/kitchen-design page now 301s to the workbench
(`ALIASES_ADD` in `core/workbench_interior.py`). The old preset copy
is gone from the page. No studio flagship exists for this tool (no
/ai-kitchen-design page), so the workbench has no studio link. The
template gained four conditional, additive pieces for this page only
(picker rows in the groups loop, a `notes` box, and picker modals
derived from modal groups) plus a tools-v1.js handler for the
pickers (tile click marks a pending selection, Confirm applies it to
the panel row and the hidden prompt value, Cancel discards) and a
notes hook that appends the Additional Information text to the
composed prompt; no other workbench page renders them. The gold
"AI-Generated Result" pill is shared with the visualizer and paint
pages; Generate and Confirm stay green.

**Watermark — REMOVED with a cleaner:** all 22 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1152×864 → (1033, 744), 1024×1024 →
(904, 904) — the mark sits a fixed ~120 px inset from the
bottom-right corner at every size — WebP quality 95, same
dimensions). The centre was confirmed on a zoomed crop of each
image (red dot dead-centre on the star in all 22) and each cleaned
image was verified visually on before/after corner sheets: the star
is gone in all 22, the room untouched apart from ~2,520 inpainted
pixels per image, with a mild softening on ten images where the star
crossed a hard edge (wood grain, marble or tile — visible only on
close inspection at 2–3× zoom, reads as natural at site display
size). No image failed the cleaning pass. The originals in
`~/workspace/user/media_library/image/` were never touched.

### Living Room Design section (2026-12-24 — owner's own photos, Living Room Design only)

The owner supplied 15 images for the Living Room Design section on
24 Dec 2026 in two batches (6 living rooms + 9 style tiles), FINAL
for this section: exactly one verified true same-room pair — the
empty old living room with striped wallpaper and brown carpet (5)
then the SAME room renovated, white walls, wood floor, beige sofa
and gallery wall (6) — plus 3 single living rooms (bright modern
white sectional, grey sofa + armchair, elegant cream) and 9 Living
Room Style grid tiles, one per style in the screenshot's grid order
(Modern, Scandinavian, Minimalist / Industrial, Bohemian, Luxury /
New Chinese, European, Mediterranean). Main workbench slider is the
empty → renovated living room (images 5 → 6); the direction is
empty → renovated, because this tool restyles a living room. The 3
singles sit in a "More living rooms to try" gallery below the
workbench. The style tiles are the panel picker — Modern is the
default, matching the renovated slider. Before this build the page
was a thin preset only (/features/tools/living-room-design rendered
200 with no workbench), and /use/ai-living-room-design was a second
thin preset page. It is now a proper workbench at the same URL:
tool switcher dropdown, upload box, a "Have a floor plan? Try Floor
Plan Rendering" link to the site's floor plan generator, the 3×3
Living Room Style tile grid, Model Basic only, Preview/History
tabs, and the gold "AI-Generated Result" pill above the slider. The
thin /use/ai-living-room-design page now 301s to the workbench
(`ALIASES_ADD` in `core/workbench_interior.py`), and the page is in
the Features menu ("Interior design" group, `core/design_directory.py`)
and on /ai-studio and the sitemap (`PAGE_ADDITIONS`). The old preset
copy is gone from the page. No studio flagship exists for this tool
(no /ai-living-room-design page), so the workbench has no studio
link. The template gained one conditional, additive piece for this
page only (the floor-plan link under the upload box) plus a small
`.wb-floor-plan-link` rule in `static/css/tools-v1.css`; no other
workbench page renders it. The gold pill is shared with the
visualizer, paint and kitchen pages; Generate stays green.

**Duplicate dropped:** a sixteenth supplied image, 3-a70df8fb.webp
(luxury living room, blue curved sofa, green marble wall, gold,
chandelier), shows the SAME room as the Luxury style tile
(6-def6ed61.webp) from a different angle. It was cleaned with the
same pass but is deliberately NOT in the tree and NOT on the page:
no room appears twice on the page, so the Luxury tile carries that
room alone.

**Watermark — REMOVED with a cleaner:** all 15 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1248×832 → (1128, 712), 1024×1024 →
(904, 904) — the mark sits a fixed ~120 px inset from the
bottom-right corner at every size — WebP quality 95, same
dimensions). The centre was confirmed on a zoomed crop of each
image (red dot dead-centre on the star in all 15) and each cleaned
image was verified visually on before/after corner sheets: the star
is gone in all 15, the room untouched apart from ~2,520 inpainted
pixels per image, with a mild softening on ten images where the
star crossed a hard edge (wood grain, marble, tile or a patterned
rug — visible only on close inspection at 2–3× zoom, reads as
natural at site display size). No image failed the cleaning pass.
The originals in `~/workspace/user/media_library/image/` were never
touched.

### Bedroom Design section (2026-12-24 — owner's own photos, Bedroom Design only)

The owner supplied 7 images for the Bedroom Design section on 24
Dec 2026 in one batch, FINAL for this section: exactly one verified
true same-room pair — the empty old bedroom with peeling floral
wallpaper and a dirty carpet (1) then the SAME room renovated, beige
walls, bed, nightstands, plants and curtains (2) — plus 5 single
bedrooms (messy kids, Japandi, beige, night blue, minimalist). Main
workbench slider is the empty → renovated bedroom (images 1 → 2);
the direction is empty → renovated, because this tool restyles a
bedroom. The 5 singles sit in a "More bedrooms to try" gallery
below the workbench. Before this build the page was already a proper
workbench (/use/ai-bedroom-design rendered 200) but with a generic
panel (Design mode / Design style pills, Model Basic + Advanced, no
slider, no pair, stock hero image) and a thin duplicate preset at
/features/tools/bedroom-design. It is now rebuilt with the owner's
images at the same URL: tool-switcher dropdown, upload box, a "Have
a floor plan? Try Floor Plan Rendering" link to the site's floor
plan generator, a Design Style picker (Scandinavian by default, as
in the screenshot), an Additional Information (Optional) box, Model
Basic only, and the gold "AI-Generated Result" pill above the
slider. The thin /features/tools/bedroom-design page now 301s to
the workbench (`ALIASES_ADD` in `core/workbench_interior.py`) — the
kitchen pattern. The menu entry "Bedroom design" already pointed at
/use/ai-bedroom-design, and the page stays on /ai-studio and the
sitemap. No studio flagship exists for this tool (no
/ai-bedroom-design page), so the workbench has no studio link. No
template or CSS change was needed this phase: the floor-plan link
and the notes box were added by the living room and kitchen phases
and render only when a page sets them. The gold pill is shared with
the visualizer, paint, kitchen and living room pages; Generate
stays green.

**Watermark — REMOVED with a cleaner:** all 7 images carried the
same small white four-point sparkle mark in the bottom-right
corner. Cleaned copies (same method: OpenCV `cv2.inpaint`,
Navier-Stokes, radius 5, star-shaped mask, canonical centres
1344×756 → (1224, 636), 1248×832 → (1128, 712), 1024×1024 →
(904, 904) — the mark sits a fixed ~120 px inset from the
bottom-right corner at every size — WebP quality 95, same
dimensions). The centre was confirmed on a zoomed crop of each
image (red dot dead-centre on the star in all 7) and each cleaned
image was verified visually on before/after corner sheets: the star
is gone in all 7, the room untouched apart from ~2,520 inpainted
pixels per image, with a mild softening on six images where the
star crossed a hard edge (skirting board, rug, tatami mat or wood
floor — visible only on close inspection at 2–3× zoom, reads as
natural at site display size). No image failed the cleaning pass.
The originals in `~/workspace/user/media_library/image/` were never
touched.

### Bathroom Design section (2026-12-24 — owner's own photos, Bathroom Design only)

The owner supplied 12 images for the Bathroom Design section on 24
Dec 2026 in two batches: 6 main images (exactly one verified true
same-room pair — the empty old bathroom with pink and cream
checkerboard tiles, a bare bulb and exposed pipes (1) then the SAME
room renovated, white marble, glass shower, freestanding tub and
wood vanity (2) — plus 4 single bathrooms: tile swatches, a 2×2
styles collage, a compact laundry bathroom and a modern white shower
room) and 6 Bathroom Elements close-ups (bathtub, shower, toilet,
sink, mirror, towel rack). Main workbench slider is the old →
renovated bathroom (images 1 → 2); the direction is old →
renovated, because this tool remodels a bathroom. The 4 singles sit
in a "More bathrooms to try" gallery below the workbench. The panel
matches the three target screenshots he sent (main workbench,
Lighting modal, Bathroom Elements modal): tool-switcher dropdown,
upload box, a "Have a floor plan? Try Floor Plan Rendering" link to
the site's floor plan generator, a Design Style picker (Scandinavian
by default, as in the screenshot), a Lighting picker row and a
Bathroom Elements picker row (both open modals with Cancel +
Confirm; Lighting is a single pick, Elements is multi-pick), a Keep
Existing Furniture toggle (off by default; when on, its text is
appended to the composed prompt), an Additional Information
(Optional) box, Model Basic only, and the gold "AI-Generated
Result" pill above the slider. The Lighting modal reuses the
kitchen's six living-room lighting thumbnails
(`USER_KITCHEN_LIGHTING_TILES`) — the owner confirmed the same
thumbnails are used in both the kitchen and the bathroom Lighting
modals and sent no new lighting images, so no new lighting files
were added; the tiles are shared references, not copies, and are not
counted twice in the upload list. The Keep Existing Furniture toggle
is a new shared control (`workbench.toggles` in
`templates/site_section.html`, `[data-prompt-toggle]` in
`static/js/tools-v1.js`, `.wb-toggle` in `static/css/tools-v1.css`)
— it renders only on pages that set it, and only this page does.
Before this build the page was already a proper workbench
(/use/ai-bathroom-design rendered 200) but with a generic panel
(Design mode / Design style pills, Model Basic + Advanced, no
slider, no pair, stock hero image) and a thin duplicate preset at
/features/tools/bathroom-design. It is now rebuilt with the owner's
images at the same URL. The thin /features/tools/bathroom-design
page now 301s to the workbench (`ALIASES_ADD` in
`core/workbench_interior.py`) — the kitchen pattern. The menu entry
"Bathroom design" already pointed at /use/ai-bathroom-design, and
the page stays on /ai-studio and the sitemap. No studio flagship
exists for this tool (no /ai-bathroom-design page), so the workbench
has no studio link.
