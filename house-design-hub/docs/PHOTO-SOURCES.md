# Photo sources — copyright record

Keep a record of where every photo on the site came from and under which
licence, in case anyone ever asks. Fill in one row per photo as photos are
added. This file lives in a public repo, so do not put anyone's private
contact details in it — photographer name / source link and licence only.
Keep any private purchase receipts or correspondence offline.

Only use photos you may use: your own photos or renders, or photos from
Unsplash, Pexels or Pixabay under a free licence that allows commercial
use (read the licence on each photo). Do **not** use pictures from Google
Images, Pinterest, Instagram, or other companies' websites.

How photos reach the site: save each photo with the exact name from the
photo list, put them in one folder, then run
`python tools/import_photos.py path/to/your/folder`. The tool crops to
16:10, shrinks and converts to WebP, strips camera/location data and
saves into `static/img/collections/`. A photo saved under a collection
slug replaces the site's own 3D render of the same name automatically;
until a photo exists the 3D render is shown, so nothing is ever blank.

## Collection photos (static/img/collections/)

Status 2026-12-05: the 26 files in `builder-examples.zip` are **not** new
photos — they are byte-identical copies of the site's own 3D renders
already in `static/img/collections/` (made by
`tools/gen_collection_images.py`). No real exterior photo has been
imported for any collection yet. When a real photo is imported, add its
row here and delete the "own render" row for that slug.

| File | Photographer / source link | Licence | Date downloaded |
|---|---|---|---|
| village-house-design.webp | Own 3D builder render (tools/gen_collection_images.py) | Own work — no third-party licence | — |
| low-cost-village-house-design.webp | Own 3D builder render | Own work | — |
| single-floor-house-design.webp | Own 3D builder render | Own work | — |
| assam-type-house-design.webp | Own 3D builder render | Own work | — |
| duplex-house-design.webp | Own 3D builder render | Own work | — |
| modern-house-design.webp | Own 3D builder render | Own work | — |
| small-house-design.webp | Own 3D builder render | Own work | — |
| minimalist-house-design.webp | Own 3D builder render | Own work | — |
| passive-house-design.webp | Own 3D builder render | Own work | — |
| 3d-house-design.webp | Own 3D builder render | Own work | — |
| house-design-plan.webp | Own floor-plan picture (already on the site) | Own work | — |
| farmhouse-design.webp | Own 3D builder render | Own work | — |
| villa-design.webp | Own 3D builder render | Own work | — |
| bungalow-design.webp | Own 3D builder render | Own work | — |
| mansion-design.webp | Own 3D builder render | Own work | — |
| traditional-house-design.webp | Own 3D builder render | Own work | — |
| contemporary-house-design.webp | Own 3D builder render | Own work | — |
| 2-bhk-house-design.webp | Own 3D builder render | Own work | — |
| 3-bhk-house-design.webp | Own 3D builder render | Own work | — |
| 4-bhk-house-design.webp | Own 3D builder render | Own work | — |
| 20x30-house-design.webp | Own 3D builder render | Own work | — |
| 30x40-house-design.webp | Own 3D builder render | Own work | — |
| 30x50-house-design.webp | Own 3D builder render | Own work | — |
| north-facing-house-design.webp | Own 3D builder render | Own work | — |
| east-facing-house-design.webp | Own 3D builder render | Own work | — |
| south-facing-house-design.webp | Own 3D builder render | Own work | — |
| west-facing-house-design.webp | Own 3D builder render | Own work | — |

## Style cards

Style cards reuse the collection files (see `STYLE_PHOTO` in `app.py`
and `STYLE_PHOTOS` in `tools/import_photos.py`): `modern.jpg` →
`modern-house-design.webp`, `villa.jpg` → `villa-design.webp`, and so
on. Two styles have no dedicated collection and share the small-house
photo: `compact.jpg` and `loft.jpg` both map to
`small-house-design.webp` — supply only one of them, or the second one
overwrites the first. `lowcost.jpg` maps to
`low-cost-village-house-design.webp`.

## Real design photos (static/img/real-photos/)

The site owner supplied these 35 images in `Images_for_real_look.zip` and confirmed ownership and full rights. Original download dates were not supplied.

| Installed filename | Original archive entry |
|---|---|
| aerial-3d-floor-plan-modern-house-garden.jpg | images.jpg |
| modern-two-storey-house-wood-facade.jpg | images (1).jpg |
| isometric-3d-interior-kitchen-living-room.jpg | images (2).jpg |
| 2d-floor-plan-two-bedroom-house.jpg | images (3).jpg |
| 2d-floor-plan-house-garage-garden.jpg | images (4).jpg |
| dollhouse-cutaway-two-storey-house-garden.jpg | images (5).jpg |
| 3d-floor-plan-top-view-three-bedroom-house.jpg | images (6).jpg |
| luxury-villa-exterior-night.jpg | images (7).jpg |
| 3d-isometric-apartment-floor-plan.jpg | images (8).jpg |
| modern-villa-swimming-pool-terrace-3d.jpg | images (9).jpg |
| modern-glass-two-storey-house-cutaway.jpg | images (10).jpg |
| modern-house-cross-section-night-living-kitchen.jpg | images (11).jpg |
| three-storey-house-cutaway-bedrooms.jpg | images (12).jpg |
| apartment-building-cutaway-night.jpg | images (13).jpg |
| two-storey-dollhouse-house-bedrooms-living.jpg | images (14).jpg |
| white-minimalist-apartment-3d-plan.jpg | images (15).jpg |
| small-apartment-3d-bedroom-kitchen-living.jpg | images (16).jpg |
| top-down-apartment-plan-dining-living.jpg | images (17).jpg |
| labelled-single-storey-dollhouse-house.jpg | images (18).jpg |
| two-storey-isometric-house-labelled-floors.jpg | images (19).jpg |
| luxury-modern-villa-pool-multi-level-cutaway.jpg | images (20).jpg |
| labelled-two-storey-glass-house.jpg | images (21).jpg |
| futuristic-curved-pod-house.jpg | images (22).jpg |
| top-down-three-bedroom-apartment-plan.jpg | images (23).jpg |
| 3d-apartment-living-dining-bedrooms.jpg | images (24).jpg |
| top-down-3d-house-plan-bedrooms-garden.jpg | images (25).jpg |
| 3d-floor-plan-dark-background-blueprint.jpg | images (26).jpg |
| small-top-down-apartment-plan.jpg | images (27).jpg |
| angular-modern-house-trees-top-view.jpg | images (28).jpg |
| large-house-pool-top-down-cutaway-garden.jpg | images (29).jpg |
| before-after-living-room-sketch-furnished.jpg | images (30).jpg |
| modern-two-storey-loft-house-glass.jpg | images (31).jpg |
| 2d-floor-plan-3d-interior-split-view.jpg | images (32).jpg |
| realistic-3d-apartment-cutaway-visualisation.webp | Realistic3DVisualization.webp |
| modern-house-exterior-pool-3d-render.webp | plan7-src-p03-edited.webp |

## Workbench tool photos (static/img/tools/) — added 2026-12-24

Fix round 2026-12-24 (Vercel look-and-feel pass): every workbench page
now has its own distinct primary photo — no image file is used as a
primary (hero, slider before/after, example image) on more than one of
the 29 workbench pages, except the one true same-room pair
`interior-design-before/after-1200.webp`, which is kept forward on
`/features/interior-design` and reversed on `/features/declutter-empty-room`
exactly as the brief required. All 90 explore cards also use distinct
images, none of which repeats any primary. New files below were
downloaded 2026-12-24, checked with `file` (JPEG) and EXIF stripped.
No photo was taken from a competitor site.

### A. The 20-image free-licence pack (v2 pack, 2026-12-21)

13 were already in `static/img/tools/`; the other 7 were copied in on
2026-12-24 and are marked ★. Full pack list with hashes is in
`~/workspace/ai-house-design/new-tool-images/README.md`.

| File | Source page | Licence | What it shows |
|---|---|---|---|
| hero-modern-house-golden-hour.jpg | https://www.pexels.com/photo/36241380/ | Pexels Licence | Modern multi-level house, warm wood panelling, golden late-afternoon light |
| floor-plan-2bhk-bungalow.jpg | https://commons.wikimedia.org/wiki/File:2_bhk_Bungalow_floor_plan.jpg | CC BY-SA 4.0 — Jithurad4539 | Dimensioned 2BHK ground-floor plan |
| floor-plan-cad-35x30-plot.jpg | https://commons.wikimedia.org/wiki/File:30BY35_home_plan_by_ER._AYUSH_TOMAR_9997233546.jpg | CC0 — Er. Ayush Tomar | Dimensioned CAD plan for a 35×30 ft plot |
| floor-plan-duplex-1395-sqft.jpg | https://commons.wikimedia.org/wiki/File:Floor_plan_1395_Sq.ft.jpg | CC BY-SA 4.0 — SmartVilla | Ground + first floor plans, 1,395 sq ft duplex |
| floor-plan-3bedroom-coloured.jpg | https://commons.wikimedia.org/wiki/File:3d_home_drawings.jpg | CC BY-SA 4.0 — S2dgent | 3-bedroom bungalow plan coloured by room use |
| interior-empty-living-room.jpg | https://www.pexels.com/photo/7031616/ | Pexels Licence | Bright empty modern room, white walls, dark wood floor, large black-framed window |
| interior-furnished-living-room.jpg | https://www.pexels.com/photo/1918291/ | Pexels Licence | Emerald velvet sofa in a brick-wall loft living room |
| interior-modern-kitchen.jpg | https://www.pexels.com/photo/8089189/ | Pexels Licence | Modern kitchen interior (Heyho) |
| interior-modern-bedroom.jpg | https://www.pexels.com/photo/4740489/ | Pexels Licence | Modern bedroom interior with mirror and carpet (Ksenia Chernaya) |
| interior-modern-bathroom.jpg | https://www.pexels.com/photo/6207947/ | Pexels Licence | Modern bathroom interior with freestanding tub (Max Vakhtbovych) |
| ★ exterior-old-house-renovation.jpg | https://www.pexels.com/photo/28885512/ | Pexels Licence | House renovation: tools and scaffolding on a house exterior |
| ★ exterior-modern-house-facade.jpg | https://www.pexels.com/photo/5178055/ | Pexels Licence | Modern house facade (Curtis Adams) |
| ★ exterior-modern-house-dusk.jpg | https://www.pexels.com/photo/13752348/ | Pexels Licence | Modern multi-level house with glass facades, lit at dusk |
| ★ exterior-modern-cottage-courtyard.jpg | https://www.pexels.com/photo/5997992/ | Pexels Licence | Courtyard of a modern cottage house (Max Vakhtbovych) |
| ★ garden-dense-planting-before.jpg | https://www.pexels.com/photo/7902925/ | Pexels Licence | Purple flowering plant on a trellis — dense planting reference |
| ★ garden-landscaped-pavers-patio.jpg | https://wordpress.org/photos/photo/887683413b/ | CC0 — WordPress Photo Directory | Landscaped patio with square pavers, shrubs, benches under trees |
| ★ patio-poolside.jpg | https://www.pexels.com/photo/31238037/ | Pexels Licence | Relaxing poolside scene |
| interior-wide-panoramic.jpg | https://www.pexels.com/photo/7195289/ | Pexels Licence | Living room with chairs near a lamp and a wooden bookcase |
| interior-empty-room-hardwood.jpg | https://www.pexels.com/photo/3935327/ | Pexels Licence | Bright empty room, polished hardwood floors, large window with blinds |
| interior-furnished-living-room-sofa-chairs.jpg | https://www.pexels.com/photo/1648776/ | Pexels Licence | Sofa and chairs in a furnished living room (Vika Glitter) |

CC BY-SA plan images above are credited by author name in the page
alt text as well as here.

### B. New Pexels photos added 2026-12-24 (59 files)

All Pexels Licence (free for commercial use, no attribution required).
Photographer is named where the source found it; where it says
"photographer not recorded", the photo page was found via a search
result that did not name one — the Pexels photo ID is the verifiable
reference. All were fetched as
`https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=1600`
(HTTP 200, verified JPEG with `file`, EXIF stripped).

**Primary photos (14) — heroes and example images:**

| File | Pexels photo page | Photographer | What it shows |
|---|---|---|---|
| interior-kitchen-white-island.jpg | https://www.pexels.com/photo/37153440/ | Curtis Adams | Kitchen with a marble island, wooden cabinets and pendant lights |
| interior-sunroom-large-windows.jpg | https://www.pexels.com/photo/34784665/ | Arshad Khan | Bright empty sunroom with large windows on two walls and a ceiling fan |
| interior-staged-living-room-neutral.jpg | https://www.pexels.com/photo/6480211/ | Max Vakhtbovych | Staged living room with a grey sofa, wooden sideboard and TV unit |
| interior-living-room-tour.jpg | https://www.pexels.com/photo/6969824/ | photographer not recorded | Furnished living room with a blue velvet sofa, palm plant and round coffee table |
| interior-empty-bedroom-set.jpg | https://www.pexels.com/photo/1648768/ | photographer not recorded | Empty bedroom set, ready to furnish |
| interior-kitchen-white-cupboards.jpg | https://www.pexels.com/photo/7535070/ | Max Vakhtbovych | Spacious kitchen with white cupboards |
| interior-bedroom-beige.jpg | https://www.pexels.com/photo/7147299/ | Max Vakhtbovych | Modern bedroom in warm beige |
| interior-bathroom-marble.jpg | https://www.pexels.com/photo/6587859/ | Max Vakhtbovych | Contemporary bathroom with shelves and marble walls |
| interior-living-room-plants.jpg | https://www.pexels.com/photo/7851903/ | Gabriela Pons | Living room with a sofa and plants |
| interior-living-room-grey-sofa.jpg | https://www.pexels.com/photo/6947280/ | photographer not recorded | Bright room with a grey tufted sofa, blue cushions and a sunburst mirror |
| interior-bedroom-cupboard.jpg | https://www.pexels.com/photo/7061070/ | Max Vakhtbovych | Bedroom interior with a bed and cupboard |
| interior-kitchen-modular-white.jpg | https://www.pexels.com/photo/1643384/ | Vecislavas Popa | White wooden modular kitchen |
| interior-bathroom-vanity-white.jpg | https://www.pexels.com/photo/1454804/ | Jean van der Meulen | White bathroom interior with vanity |
| interior-walk-in-closet.jpg | https://www.pexels.com/photo/6670657/ | Huy Quang Nguyễn | Walk-in closet with hanging clothes |

**Explore-card photos (45):**

| File | Pexels photo page | Photographer | What it shows |
|---|---|---|---|
| interior-living-room-neutral.jpg | https://www.pexels.com/photo/6587890/ | Max Vakhtbovych | Living room in soft neutrals |
| interior-living-room-kitchen-zone.jpg | https://www.pexels.com/photo/6890400/ | Max Vakhtbovych | Light living room with a small kitchen zone |
| interior-living-room-wood-furniture.jpg | https://www.pexels.com/photo/6890394/ | Max Vakhtbovych | Modern room with wooden furniture and a couch |
| interior-living-room-couch-tv.jpg | https://www.pexels.com/photo/6527055/ | Max Vakhtbovych | Light living room with a couch and TV |
| interior-living-room-festive.jpg | https://www.pexels.com/photo/19465372/ | Valeria Boltneva | Living room decorated for Christmas: tree, fairy lights, white sofa |
| interior-living-room-beige-sofa.jpg | https://www.pexels.com/photo/276528/ | photographer not recorded | Beige 3-seat sofa in a living room |
| interior-living-room-furniture.jpg | https://www.pexels.com/photo/3457299/ | photographer not recorded | Living room with furniture |
| interior-living-room-brown-couch.jpg | https://www.pexels.com/photo/1090092/ | photographer not recorded | Brown couch under two horse paintings |
| interior-living-room-white-couch.jpg | https://www.pexels.com/photo/11296215/ | Vidal Balielo Jr | White couch in a living room |
| interior-living-room-leather.jpg | https://www.pexels.com/photo/19966812/ | Alex Tyson | Wide-angle apartment with brown leather furniture |
| interior-living-room-fireplace.jpg | https://www.pexels.com/photo/9890644/ | photographer not recorded | Sunlit timber living room with a fireplace and dark sofas |
| interior-living-room-daybed-window.jpg | https://www.pexels.com/photo/1484981/ | photographer not recorded | Daybed with floral cushions and a reading chair by a sunny window |
| interior-living-room-tv.jpg | https://www.pexels.com/photo/1571458/ | Vecislavas Popa | Living room with a flat-screen TV |
| interior-living-room-plant-filled.jpg | https://www.pexels.com/photo/4740484/ | photographer not recorded | Modern living room with furniture and plants |
| interior-living-room-glass-table.jpg | https://www.pexels.com/photo/2121120/ | photographer not recorded | Glass-top centre table near a grey armchair |
| interior-dining-room-wooden-set.jpg | https://www.pexels.com/photo/1571463/ | photographer not recorded | Round brown wooden 5-piece dining set in a room |
| interior-living-room-chandelier.jpg | https://www.pexels.com/photo/10974994/ | ZUMRAD NORMATOVA | Chandelier over an armchair |
| interior-kitchen-navy-lower.jpg | https://www.pexels.com/photo/6438745/ | photographer not recorded | Navy lower cabinets with white glass-front uppers |
| interior-kitchen-charcoal-oak.jpg | https://www.pexels.com/photo/28055253/ | photographer not recorded | Charcoal cabinets with white uppers and a light oak island top |
| interior-kitchen-black-white-island.jpg | https://www.pexels.com/photo/7061393/ | photographer not recorded | Glossy black tall units with a white island |
| interior-kitchen-dark-wood.jpg | https://www.pexels.com/photo/6283972/ | photographer not recorded | Dark wood island and tall units with white wall cabinets |
| interior-kitchen-wood-peninsula.jpg | https://www.pexels.com/photo/6508347/ | photographer not recorded | White cabinets with a warm wood peninsula and splashback |
| interior-kitchen-oak-niches.jpg | https://www.pexels.com/photo/6956109/ | photographer not recorded | White cabinets with warm oak open niches |
| interior-kitchen-blush-island.jpg | https://www.pexels.com/photo/7533764/ | photographer not recorded | Blush beige island with white and pale grey cabinets |
| interior-kitchen-plants-island.jpg | https://www.pexels.com/photo/1358900/ | Rene Terp | Minimalist white kitchen with plants on the island |
| interior-kitchen-two-tone.jpg | https://www.pexels.com/photo/34558075/ | photographer not recorded | Two-tone kitchen cabinets |
| interior-kitchen-black-gloss.jpg | https://www.pexels.com/photo/6265836/ | Max Vakhtbovych | Black gloss cabinets with a white island |
| interior-kitchen-contemporary.jpg | https://www.pexels.com/photo/7535019/ | Max Vakhtbovych | Contemporary kitchen interior |
| interior-kitchen-design.jpg | https://www.pexels.com/photo/4800179/ | photographer not recorded | Kitchen design |
| interior-bedroom-grey-carpet.jpg | https://www.pexels.com/photo/12277952/ | dada_design | Grey carpet under a bed |
| interior-bedroom-neutral-cushions.jpg | https://www.pexels.com/photo/19878512/ | Lisa Anna | Neutral-colour bedroom with cushions on the bed |
| interior-bedroom-comfort-bed.jpg | https://www.pexels.com/photo/10827376/ | Curtis Adams | Comfort bed in a bedroom |
| interior-bedroom-minimalist-light.jpg | https://www.pexels.com/photo/36543166/ | Christian Ventura | Modern minimalist bedroom with natural light |
| interior-bedroom-grey-walls.jpg | https://www.pexels.com/photo/7055757/ | Pavel Danilyuk | Bedroom with grey walls and a wooden floor |
| interior-bedroom-throw-pillow.jpg | https://www.pexels.com/photo/4440220/ | photographer not recorded | White and brown throw pillow on a white bed |
| interior-bedroom-coffee-book.jpg | https://www.pexels.com/photo/5591676/ | photographer not recorded | Coffee and a book on a comfortable bed |
| interior-bathroom-minimalist-light.jpg | https://www.pexels.com/photo/35618210/ | photographer not recorded | Modern minimalist bathroom with natural light |
| interior-bathroom-black-white.jpg | https://www.pexels.com/photo/29139295/ | Aruuke Osmonova-Lobian | Modern black and white bathroom interior |
| interior-bathroom-remodel.jpg | https://www.pexels.com/photo/2988865/ | Terry Magallanes | Bathroom interior |
| interior-bathroom-wood-panels.jpg | https://www.pexels.com/photo/8143713/ | Max Vakhtbovych | Bathroom / comfort room with wood panels |
| interior-bathroom-toilet-black-white.jpg | https://www.pexels.com/photo/19980239/ | Alex Tyson | Toilet in a black and white bathroom |
| interior-closet-clothes-hanging.jpg | https://www.pexels.com/photo/7587468/ | photographer not recorded | Walk-in closet with clothes hanging |
| interior-closet-white.jpg | https://www.pexels.com/photo/5705477/ | Anastasia Shuraeva | White wooden closet |
| interior-closet-drawer.jpg | https://www.pexels.com/photo/5705490/ | Anastasia Shuraeva | White drawer in a wardrobe |
| interior-conservatory-windows.jpg | https://www.pexels.com/photo/39597453/ | photographer not recorded | Bright conservatory interior with large windows |

Note: Pexels photo 1027516 ("living room with couches and coffee
table") was tried for an explore card and returned HTTP 404, so it
was not used; 19465372 was used instead.

### C. Already in the tree before this fix round — source not recorded here

These three files were already in `static/img/tools/` when the fix
round started (added during the 2026-12-24 rebuild) and no source was
recorded for them in this file. Do not treat this as a licence record
— confirm each file's source before reusing it anywhere new.

| File | Status |
|---|---|
| backyard-wooden-deck.jpg | Source not recorded |
| cabinet-walk-in-closet.jpg | Source not recorded |
| garden-patio-seating.jpg | Source not recorded |

### D. Owner-supplied photos (v3, 24 Dec 2026) — Interior Design only

The site owner supplied these six images himself on 24 Dec 2026 for
the Interior Design section. Source: owner-supplied, 24 Dec 2026.
They are used ONLY on `/features/interior-design` — nowhere else on
the site. The two 3×3 collages were cropped into 18 tiles
(384×288 each) for the styles grid; the collage files themselves are
not shipped in the tree. To swap in a later owner image for a section,
replace the file in this table and keep the same filename, or add a
new row here and point the page's workbench entry at it.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-interior-before.webp | /features/interior-design | Before/after slider (before), example-image modal (empty room) | 1.webp — empty minimalist living room, same room as the after |
| user-interior-after.webp | /features/interior-design | Before/after slider (after), hero image, worked-example preview | 2.webp — the same room furnished, mid-century modern |
| user-interior-cream.webp | /features/interior-design | Capabilities section figure | 3.webp — furnished cream living room |
| user-room-scan.webp | /features/interior-design | Capabilities section figure, below the cards (room-analysis visual) | 4.webp — living room with room-scan overlay |
| user-style-01.webp | /features/interior-design | Styles grid tile — Scandinavian | 5.webp, row 1 col 1 (cropped) |
| user-style-02.webp | /features/interior-design | Styles grid tile — Boho | 5.webp, row 1 col 2 (cropped) |
| user-style-03.webp | /features/interior-design | Styles grid tile — Japandi | 5.webp, row 1 col 3 (cropped) |
| user-style-04.webp | /features/interior-design | Styles grid tile — Minimalist | 5.webp, row 2 col 1 (cropped) |
| user-style-05.webp | /features/interior-design | Styles grid tile — Mid-Century | 5.webp, row 2 col 2 (cropped) |
| user-style-06.webp | /features/interior-design | Styles grid tile — Modern | 5.webp, row 2 col 3 (cropped) |
| user-style-07.webp | /features/interior-design | Styles grid tile — Coastal | 5.webp, row 3 col 1 (cropped) |
| user-style-08.webp | /features/interior-design | Styles grid tile — Rustic | 5.webp, row 3 col 2 (cropped) |
| user-style-09.webp | /features/interior-design | Styles grid tile — Contemporary | 5.webp, row 3 col 3 (cropped) |
| user-style-10.webp | /features/interior-design | Styles grid tile — Curved modern | 6.webp, row 1 col 1 (cropped) |
| user-style-11.webp | /features/interior-design | Styles grid tile — Sectional contemporary | 6.webp, row 1 col 2 (cropped) |
| user-style-12.webp | /features/interior-design | Styles grid tile — Modern luxe | 6.webp, row 1 col 3 (cropped) |
| user-style-13.webp | /features/interior-design | Styles grid tile — Moody industrial | 6.webp, row 2 col 1 (cropped) |
| user-style-14.webp | /features/interior-design | Styles grid tile — Bright Scandinavian | 6.webp, row 2 col 2 (cropped) |
| user-style-15.webp | /features/interior-design | Styles grid tile — Japandi calm | 6.webp, row 2 col 3 (cropped) |
| user-style-16.webp | /features/interior-design | Styles grid tile — Warm mid-century | 6.webp, row 3 col 1 (cropped) |
| user-style-17.webp | /features/interior-design | Styles grid tile — Industrial brick | 6.webp, row 3 col 2 (cropped) |
| user-style-18.webp | /features/interior-design | Styles grid tile — Boho rattan | 6.webp, row 3 col 3 (cropped) |

### E. Owner-supplied photos — AI Cabinet Design (24 Dec 2026, three batches, 22 images)

The site owner supplied these twenty-two images himself on 24 Dec 2026
for the AI Cabinet Design section only. Source: owner-supplied,
24 Dec 2026. They are used ONLY on `/features/tools/cabinet-design` —
nowhere else on the site. **Final count: six verified true
before/after pairs (12 images) + ten single example images.**
The six pairs are all same-room pairs — same walls, windows, layout
and viewpoint: the same vanity in oak then white (the MAIN slider in
the preview box, matching the owner's target screenshot), the same
vanity in white then wood (finish change), the same kitchen before
and after renovation, the same closet with wire shelving then
built-in wardrobes, the same fireplace wall bare then built-in, and
the same laundry room with wire shelves then built-in mudroom
cabinets. The other ten images (3, 4, 5, 6, 9, 10, 19, 20, 21, 22)
are different rooms from each other, so they are single example /
idea cards only — no two of them are paired. Eight pairs is NOT
possible from these 22 without pairing different rooms, which the
owner forbade; he confirmed on 24 Dec that six pairs is enough and
no more cabinet images are coming. The explore grid
and the `extra_sliders` list in `core/workbench_interior.py` are plain
data lists — to add a later owner image for this section, copy the
file into `static/img/tools/`, add a row here, and append a card (or
an `extra_sliders` entry) to the cabinet page's workbench entry. To
swap an image, replace the file and keep the same filename.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** every one of
these twenty-two images carried a small white four-point sparkle
mark in the bottom-right corner (the AI-generation mark). The files
in the tree are CLEANED copies: the mark was removed with OpenCV
`cv2.inpaint` (Navier-Stokes, radius 5) over a star-shaped mask
centred at the mark — canonical centres 1344×756 → (1224, 636),
1152×864 → (1033, 744) — saved WebP quality 95, same dimensions.
Each cleaned image was verified visually (before/after corner
sheets): the star is gone in all 22, the room is untouched apart
from the ~2,520 inpainted pixels, with only a mild softening on five
images where the star crossed a textured edge (modern kitchen
plinth, walk-in closet wood door, lit-fireplace floor, cream-oak
chair, white-island cabinet edge). The originals in
`~/workspace/user/media_library/image/` were never touched. If the
owner later sends a fresh export without the mark, it can replace
the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-cabinet-vanity-white.webp | /features/tools/cabinet-design | First extra slider (before), example-image modal | 1_cabinate.webp — white bathroom vanity, marble top, gold handles |
| user-cabinet-vanity-wood.webp | /features/tools/cabinet-design | First extra slider (after), bathroom-vanity idea card, example-image modal | 2_cabinet.webp — the SAME vanity in natural wood, silver knobs |
| user-cabinet-closet-walkin.webp | /features/tools/cabinet-design | Walk-in closet idea card | 3-087b1356.webp — walk-in closet, white + light-wood wardrobes, centre island |
| user-cabinet-kitchen-modern.webp | /features/tools/cabinet-design | Modern kitchen idea card | watermarked_img_11988114377243150463.webp — modern beige kitchen, louvred uppers |
| user-cabinet-kitchen-farmhouse.webp | /features/tools/cabinet-design | Farmhouse kitchen idea card | 5-cebc9303.webp — farmhouse kitchen, white + natural wood, farmhouse sink |
| user-cabinet-builtin-fireplace.webp | /features/tools/cabinet-design | Built-in storage idea card | 6-51211559.webp — built-in fireplace wall with beige cabinets and shelves |
| user-cabinet-kitchen-old.webp | /features/tools/cabinet-design | Second slider (before) | 7.webp — old dated oak kitchen, white fridge |
| user-cabinet-kitchen-renovated.webp | /features/tools/cabinet-design | Second slider (after) | 8.webp — the SAME kitchen renovated, flat matte cabinets |
| user-cabinet-kitchen-darkwood.webp | /features/tools/cabinet-design | Custom storage idea card | 9.webp — dark wood kitchen, double sink, black dishwasher |
| user-cabinet-kitchen-cream-oak.webp | /features/tools/cabinet-design | Cream and oak kitchen idea card | 10.webp — kitchen, cream uppers + oak lowers, wood worktop |
| user-cabinet-vanity-oak.webp | /features/tools/cabinet-design | Centrepiece slider (before) — MAIN pair, example-image modal | 11.webp — bathroom vanity in oak, beige top, triple mirror |
| user-cabinet-vanity-white2.webp | /features/tools/cabinet-design | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 12.webp — the SAME vanity in white with a marble top |
| user-cabinet-closet-wire.webp | /features/tools/cabinet-design | Third slider (before) | 13.webp — plain wire-shelving closet, same doorway view |
| user-cabinet-closet-builtin.webp | /features/tools/cabinet-design | Third slider (after) | 14.webp — the SAME closet renovated into built-in white+wood wardrobes with centre island |
| user-cabinet-fireplace-wall-before.webp | /features/tools/cabinet-design | Fourth slider (before) | 15.webp — bare living-room wall with fireplace, one chair, lamp |
| user-cabinet-fireplace-builtin.webp | /features/tools/cabinet-design | Fourth slider (after) | 16.webp — the SAME wall with built-in white bookshelves + cabinets around the fireplace |
| user-cabinet-laundry-wire.webp | /features/tools/cabinet-design | Fifth slider (before) | 17.webp — laundry room, bare wire shelves, storage bins |
| user-cabinet-laundry-builtin.webp | /features/tools/cabinet-design | Fifth slider (after) | 18.webp — the SAME laundry room renovated into built-in white+wood mudroom/laundry cabinets with bench, baskets, shoe cubbies |
| user-cabinet-kitchen-white-island.webp | /features/tools/cabinet-design | White kitchen idea card | 19.webp — white kitchen with island, marble top, gold knobs |
| user-cabinet-vanity-gold.webp | /features/tools/cabinet-design | White marble vanity idea card | 20.webp — white bathroom vanity, marble top, gold faucet, black-framed mirror |
| user-cabinet-closet-white-island.webp | /features/tools/cabinet-design | White walk-in closet idea card | 21.webp — large white walk-in closet with centre island |
| user-cabinet-fireplace-builtin-lit.webp | /features/tools/cabinet-design | Built-in bookshelves idea card (different room from 16: lit fire, different mantel/art) | 22.webp — fireplace wall with white built-in bookshelves/cabinets, fire lit |

**Section closed (24 Dec 2026):** the owner confirmed 22 images is
final for Cabinet Design — no more batches are coming. The open
slots below stay available only if he changes his mind. The explore
grid takes more cards (append to `explore.cards` in
`core/workbench_interior.py` — the grid wraps to a new row); the
`extra_sliders` list takes more before/after pairs (append a dict to
`USER_CABINET_EXTRA_SLIDERS`); the `example_images` modal takes more
example photos (append a tuple). Useful gaps the owner could fill:
a bedroom wardrobe pair, a TV-unit / living-room built-in pair, and a
pantry / tall-unit example.

### F. Owner-supplied photos — AI Room Cleaner (24 Dec 2026, 8 images)

The site owner supplied these eight images himself on 24 Dec 2026
for the AI Room Cleaner section only. Source: owner-supplied,
24 Dec 2026. They are used ONLY on `/features/declutter-empty-room`
— nowhere else on the site. **Final count: four verified true
before/after pairs (8 images), no singles.** The four pairs are all
same-room pairs — same walls, windows, layout and viewpoint. The
cleaner REMOVES furniture, so every pair runs furnished → empty
(the reverse of the interior and cabinet pages): the same living
room furnished then empty (the MAIN slider in the preview box,
matching the owner's target screenshot), the same sage-green room
furnished then empty, the same open-plan kitchen and living room
furnished then empty, and the same sea-view room furnished then
empty. No two images from different pairs are combined anywhere.
The `extra_sliders` list in `core/workbench_interior.py` is a plain
data list — to add a later owner pair for this section, copy the two
files into `static/img/tools/`, add rows here, and append a dict to
`USER_CLEANER_EXTRA_SLIDERS`. To swap an image, replace the file and
keep the same filename.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** every one of
these eight images carried the same small white four-point sparkle
mark in the bottom-right corner (the AI-generation mark). The files
in the tree are CLEANED copies: the mark was removed with OpenCV
`cv2.inpaint` (Navier-Stokes, radius 5) over a star-shaped mask
centred at the mark — canonical centre 1344×756 → (1224, 636); all
eight images are 1344×756, so the one centre applied to all of
them — saved WebP quality 95, same dimensions. The centre was
confirmed on a zoomed crop of each image (the star sits dead-centre
on (1224, 636) in all eight). Each cleaned image was verified
visually (before/after corner sheets): the star is gone in all 8,
the room is untouched apart from the ~2,520 inpainted pixels, with
only a mild softening on two images where the star crossed a
textured edge (open-plan wood floor, sea-view sofa fabric). The
originals in `~/workspace/user/media_library/image/` were never
touched. If the owner later sends a fresh export without the mark,
it can replace the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-cleaner-living-furnished.webp | /features/declutter-empty-room | Centrepiece slider (before) — MAIN pair, example-image modal | 2-dbe9f324.webp — living room furnished, beige sofa, coffee table, rug, curtains |
| user-cleaner-living-empty.webp | /features/declutter-empty-room | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 1-75d71b03.webp — the SAME living room empty, dark wood floor, window and doorway kept |
| user-cleaner-sage-furnished.webp | /features/declutter-empty-room | First extra slider (before), example-image modal | 4-5d684034.webp — sage-green room furnished, grey sofas, round coffee table, rug, plant |
| user-cleaner-sage-empty.webp | /features/declutter-empty-room | First extra slider (after), example-image modal | 3-42edc617.webp — the SAME sage-green room empty, light wood floor, three art frames |
| user-cleaner-openplan-furnished.webp | /features/declutter-empty-room | Second extra slider (before) | 6-2dfc82fc.webp — open-plan kitchen and living room furnished, grey sectional, black coffee table, island stools |
| user-cleaner-openplan-empty.webp | /features/declutter-empty-room | Second extra slider (after) | 5-1bb5d952.webp — the SAME open-plan room empty, dark wood floor and white kitchen kept |
| user-cleaner-seaview-furnished.webp | /features/declutter-empty-room | Third extra slider (before) | 8-a1737075.webp — sea-view room furnished, dark sofas, TV on a white unit |
| user-cleaner-seaview-empty.webp | /features/declutter-empty-room | Third extra slider (after) | 7-2852dcd0.webp — the SAME sea-view room empty, dark feature wall, tiled floor, big windows |

### G. Owner-supplied photos — AI Furniture Replacement (24 Dec 2026, 10 images)

The site owner supplied these ten images himself on 24 Dec 2026
for the AI Furniture Replacement section only (first eight, then two
more forming a fifth pair). Source: owner-supplied, 24 Dec 2026.
They are used ONLY on `/features/tools/furniture-replacement` —
nowhere else on the site. **Final count: five verified true
before/after pairs (10 images), no singles.** The five pairs are all
same-room pairs — same walls, windows, layout and viewpoint. Both
sides are furnished: Before = OLD furniture, After = NEW furniture
in the same room — the same living room with old olive sofas then a
new grey leather sofa (the MAIN slider in the preview box), the same
coffered-ceiling room with a dark sofa and green chairs then a cream
sofa and tan chairs, the same stone-fireplace room with burgundy
velvet chairs then leather and beige armchairs, the same bedroom
with a black metal bed then a navy velvet bed, and the same kitchen
with white gloss cabinets then natural wood cabinets. No two images
from different pairs are combined anywhere. The `extra_sliders`
list in `core/workbench_interior.py` is a plain data list — to add a
later owner pair for this section, copy the two files into
`static/img/tools/`, add rows here, and append a dict to
`USER_FURNITURE_EXTRA_SLIDERS`. To swap an image, replace the file
and keep the same filename.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** every one of
these ten images carried the same small white four-point sparkle
mark in the bottom-right corner (the AI-generation mark). The files
in the tree are CLEANED copies: the mark was removed with OpenCV
`cv2.inpaint` (Navier-Stokes, radius 5) over a star-shaped mask
centred at the mark — canonical centres 1344×756 → (1224, 636),
1152×864 → (1033, 744); eight images are 1344×756 and the coffered
pair is 1152×864 — saved WebP quality 95, same dimensions. The
centre was confirmed on a zoomed crop of each image (the star sits
dead-centre on its canonical centre in all ten). Each cleaned image
was verified visually (before/after corner sheets): the star is
gone in all 10, the room is untouched apart from the ~2,520
inpainted pixels, with only a mild softening on six images where
the star crossed a textured edge (living-room TV units, coffered
side tables, fireplace chair leg, bedroom curtain hem, kitchen
cabinet seams). The originals in
`~/workspace/user/media_library/image/` were never touched. If the
owner later sends a fresh export without the mark, it can replace
the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-furniture-living-old.webp | /features/tools/furniture-replacement | Centrepiece slider (before) — MAIN pair, example-image modal | 2-45ab9169.webp — living room, old olive patterned sofas, round wooden coffee table, dark wood TV unit |
| user-furniture-living-new.webp | /features/tools/furniture-replacement | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 1-2b5fbbf4.webp — the SAME living room, new light grey L-shaped leather sofa, wood coffee table, light wood TV unit |
| user-furniture-coffered-old.webp | /features/tools/furniture-replacement | First extra slider (before), example-image modal | 3-75e9bb8d.webp — coffered-ceiling room, dark grey sofa, green + brown leather chairs, wicker coffee table |
| user-furniture-coffered-new.webp | /features/tools/furniture-replacement | First extra slider (after), example-image modal | 4-caf0b7bf.webp — the SAME room, cream sofa, tan leather chairs, light wood coffee table + brown ottoman |
| user-furniture-fireplace-old.webp | /features/tools/furniture-replacement | Second extra slider (before) | 5-a6d761c1.webp — stone-fireplace room, blue built-in shelves, two burgundy velvet chairs, glass coffee table |
| user-furniture-fireplace-new.webp | /features/tools/furniture-replacement | Second extra slider (after) | 6-f6f241b5.webp — the SAME room, brown leather armchair + beige armchair, dark wood coffee table |
| user-furniture-bedroom-old.webp | /features/tools/furniture-replacement | Third extra slider (before) | 7-51f5cbe2.webp — bedroom, black metal bed frame, grey linen bedding, light wood nightstand, sheer white curtains |
| user-furniture-bedroom-new.webp | /features/tools/furniture-replacement | Third extra slider (after) | 8-1089b01c.webp — the SAME bedroom, navy velvet upholstered bed, navy bedding, dark blue curtains, brass nightstand with lamp |
| user-furniture-kitchen-white.webp | /features/tools/furniture-replacement | Fourth extra slider (before) | 9-f78f725e.webp — kitchen, white gloss cabinets, stainless steel countertop |
| user-furniture-kitchen-wood.webp | /features/tools/furniture-replacement | Fourth extra slider (after) | 10-c4139193.webp — the SAME kitchen, natural wood cabinets, white countertop, hanging pans |

### H. Owner-supplied photos — AI Furniture Generator (24 Dec 2026, 16 images, "for now")

The site owner supplied these sixteen images himself on 24 Dec 2026
for the AI Furniture Generator section only (first eight, then eight
more — the second batch arrived while the section was being built).
Source: owner-supplied, 24 Dec 2026. They are used ONLY on
`/features/tools/furniture-generator` — nowhere else on the site.
**Count: one verified true before/after pair (2 images) + 14 single
concept images. No count is promised in the page copy — the owner
said these 16 are "for now" and more may follow.** The one pair is
a same-room pair — same walls, windows, layout and viewpoint: the
empty living room with the gold ring chandelier (1-20a624f2.webp)
then the SAME room furnished with burnt-orange sofas
(2-6c0f032a.webp) — the MAIN slider in the preview box, empty →
furnished, because this tool generates furniture into an empty
room. The other 14 are singles for the "Furniture concepts to try"
gallery: a blueprint/hologram concept, a dark brown leather chair,
a cream bouclé sofa, a teddy-bear chair, a tan leather chair, a
sage green sofa, a beige linen sofa, a brown leather sofa, an
office chair, a dining chair, a Japandi bedroom, a futuristic smart
bed, a media console, and an oak dining set. **Images 4 and 7 are
the SAME chair design in two colours (dark brown vs tan leather) —
colour variants, NOT a before/after pair: they are never
slider-paired, each appears once, as a gallery tile.** No two
images are combined into a pair anywhere on this page. The gallery
is a plain data list (`USER_GENERATOR_CONCEPTS` in
`core/workbench_interior.py`) — to add a later owner image for this
section, copy the file into `static/img/tools/`, add a row here,
and append a (src, label, alt) tuple to the list. To swap an image,
replace the file and keep the same filename.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** all sixteen
images carried the same small white four-point sparkle mark in the
bottom-right corner (the AI-generation mark). The files in the tree
are CLEANED copies: the mark was removed with OpenCV `cv2.inpaint`
(Navier-Stokes, radius 5) over a star-shaped mask centred at the
mark — canonical centres 1344×756 → (1224, 636), 1152×864 →
(1033, 744), 1024×1024 → (904, 904). The mark sits a fixed ~120 px
inset from the bottom-right corner at every size, which is how the
1024×1024 centre was fixed: the first guess (925, 875) missed the
star, a 4× close-up put it at (904, 904), and the zoom sheet then
confirmed the red dot dead-centre on the star in all 16 images.
Saved WebP quality 95, same dimensions. Each cleaned image was
verified visually (before/after corner sheets): the star is gone in
all 16, the room is untouched apart from the ~2,520 inpainted
pixels, with only a mild softening on seven images where the star
crossed a textured edge (furnished TV unit, blueprint rug, teddy
rug, beige rug, leather coffee table, Japandi tatami, media-console
rug). The originals in `~/workspace/user/media_library/image/`
were never touched. If the owner later sends a fresh export without
the mark, it can replace the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-generator-room-empty.webp | /features/tools/furniture-generator | Centrepiece slider (before) — MAIN pair, example-image modal | 1-20a624f2.webp — empty living room, gold ring chandelier, beige curtains, big window, TV right, light wood floor |
| user-generator-room-furnished.webp | /features/tools/furniture-generator | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 2-6c0f032a.webp — the SAME room furnished, burnt-orange sofas, round wood coffee table, art, lamps, bookshelf |
| user-generator-concept-blueprint.webp | /features/tools/furniture-generator | Concepts gallery tile | 3-a35204c4.webp — living room, beige sofa, coffee table with a blueprint roll and a holographic 3D wireframe house projection |
| user-generator-chair-brown.webp | /features/tools/furniture-generator | Concepts gallery tile | 4-25a75f12.webp — dark brown leather wingback lounge chair on a chrome disc base, studio shot |
| user-generator-sofa-boucle.webp | /features/tools/furniture-generator | Concepts gallery tile | 5-d0b4e75b.webp — cream bouclé curved sofa + travertine coffee table |
| user-generator-chair-teddy.webp | /features/tools/furniture-generator | Concepts gallery tile | 6-cf46c032.webp — transparent teddy-bear chair filled with flowers + fairy lights, grey cushion |
| user-generator-chair-tan.webp | /features/tools/furniture-generator | Concepts gallery tile | 7-5a62ac51.webp — tan leather lounge chair, black metal legs, studio shot — SAME chair design as 4, different colour, NOT a pair |
| user-generator-sofa-sage.webp | /features/tools/furniture-generator | Concepts gallery tile | 8-88356f1d.webp — sage green 3-seater linen sofa, studio shot |
| user-generator-sofa-beige.webp | /features/tools/furniture-generator | Concepts gallery tile | 9-92f0465d.webp — beige linen sofa in a bright living room, round wood coffee table, fiddle-leaf fig |
| user-generator-sofa-leather.webp | /features/tools/furniture-generator | Concepts gallery tile | 10-d4a2c5a5.webp — brown leather sofa, black abstract art, concrete floor |
| user-generator-chair-office.webp | /features/tools/furniture-generator | Concepts gallery tile | 11-ea13fcd4.webp — black mesh ergonomic office chair, studio shot |
| user-generator-chair-dining.webp | /features/tools/furniture-generator | Concepts gallery tile | 12-a8690245.webp — walnut dining chair with grey cushion, studio shot |
| user-generator-bedroom-japandi.webp | /features/tools/furniture-generator | Concepts gallery tile | 13-aad028ca.webp — Japandi bedroom, light wood platform bed, tatami mats, paper lantern |
| user-generator-bedroom-futuristic.webp | /features/tools/furniture-generator | Concepts gallery tile | 14-7d89bb70.webp — futuristic smart bed, blue LED, holographic displays, city view |
| user-generator-media-console.webp | /features/tools/furniture-generator | Concepts gallery tile | 15-41d36b2a.webp — wall-mounted TV + dark grey floating media console |
| user-generator-dining-set.webp | /features/tools/furniture-generator | Concepts gallery tile | 16-42512dd3.webp — light oak dining table + 4 chairs, studio shot |

### I. Owner-supplied photos — AI Furniture Visualizer (24 Dec 2026, 6 images)

The site owner supplied these six images himself on 24 Dec 2026
for the AI Furniture Visualizer section only. Source:
owner-supplied, 24 Dec 2026. They are used ONLY on
`/features/tools/furniture-visualizer` — nowhere else on the site.
**Count: one verified true before/after pair (2 images) + 4 single
room visuals. No count is promised in the page copy.** The one pair
is a same-room pair — same walls, windows, layout and viewpoint:
the empty living room with the big black-frame window
(1-a57e0b40.webp) then the SAME room furnished with a green sofa,
an oval wood coffee table and a tan leather chair
(2-c821ce41.webp) — the MAIN slider in the preview box, empty →
furnished, because this tool visualizes furniture in an empty
room. The other 4 are singles for the "Furniture looks to try"
gallery and the "Upload furniture images" box: a green-sofa living
room, a living room with a product strip, a leather-chair corner,
and a living room with a selection box around a tan leather chair.
No two images are combined into a pair anywhere on this page. The
gallery is a plain data list (`USER_VISUALIZER_EXAMPLES` in
`core/workbench_interior.py`) — to add a later owner image for this
section, copy the file into `static/img/tools/`, add a row here,
and append a (src, label, alt) tuple to the list. To swap an image,
replace the file and keep the same filename. The page layout
follows the competitor screenshot the owner sent the same day
(controls left, big preview right, Preview/History tabs, tool
switcher, Creative/Precise mode toggle, room-photo upload plus a
furniture-images upload box, Generate at the panel bottom) in the
site's own green/white/black theme — the Generate button is green,
not the competitor's red; the "AI-Generated Result" pill above the
slider is gold as in the screenshot. No competitor text was
copied: the headline and copy are the site's own words.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** all six
images carried the same small white four-point sparkle mark in the
bottom-right corner (the AI-generation mark). The files in the tree
are CLEANED copies: the mark was removed with OpenCV `cv2.inpaint`
(Navier-Stokes, radius 5) over a star-shaped mask centred at the
mark — canonical centres 1344×756 → (1224, 636), 1152×864 →
(1033, 744). The mark sits a fixed ~120 px inset from the
bottom-right corner at every size. The zoom sheet confirmed the red
dot dead-centre on the star in all 6 images before cleaning. Saved
WebP quality 95, same dimensions. Each cleaned image was verified
visually (before/after corner sheets): the star is gone in all 6,
the room is untouched apart from the ~2,520 inpainted pixels, with
only a mild softening on three images where the star crossed a
textured edge (furnished chair leg, green-sofa rug, product-strip
rug). The originals in `~/workspace/user/media_library/image/`
were never touched. If the owner later sends a fresh export without
the mark, it can replace the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-visualizer-room-empty.webp | /features/tools/furniture-visualizer | Centrepiece slider (before) — MAIN pair, example-image modal | 1-a57e0b40.webp — empty living room, white walls, big black-frame window, plant, rug, wood floor |
| user-visualizer-room-furnished.webp | /features/tools/furniture-visualizer | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 2-c821ce41.webp — the SAME room furnished, green sofa, oval wood coffee table, tan leather chair, same window/plant/rug |
| user-visualizer-living-green.webp | /features/tools/furniture-visualizer | Looks gallery tile + furniture-images box thumbnail | 3-21beaf06.webp — different living room, green sofa + cream bouclé chair + rust chair, grid window, sideboard, art |
| user-visualizer-living-products.webp | /features/tools/furniture-visualizer | Looks gallery tile + furniture-images box thumbnail | 4-eaf13fd1.webp — living room, green sofa + rust armchair + round wood coffee table, with a product strip bottom-left (green sofa, rust chair, round table thumbnails) |
| user-visualizer-corner-chair.webp | /features/tools/furniture-visualizer | Looks gallery tile + furniture-images box thumbnail | 5-50cc2165.webp — living room corner, black fluted sideboard, tan leather swivel chair, arc floor lamp, abstract art |
| user-visualizer-select-chair.webp | /features/tools/furniture-visualizer | Looks gallery tile + furniture-images box thumbnail | 6-1d401365.webp — living room, cream sofa + tan leather chair with a dashed selection box + cursor around the chair |

### J. Owner-supplied photos — Paint Color Visualizer (24 Dec 2026, 12 images, FINAL)

The site owner supplied these twelve images himself on 24 Dec 2026
in two batches (8 + 4) for the Paint Color Visualizer section only.
Source: owner-supplied, 24 Dec 2026. They are used ONLY on
`/features/material-color-swap` — nowhere else on the site.
**Count: two verified true before/after pairs (4 images) + 4 single
colour-example rooms + 4 extra vaulted-room colour variants. No count
is promised in the page copy.** Pair A is a same-room pair — same
walls, windows, layout and viewpoint: the living room + kitchen with
white walls (1-8363f014.webp) then the SAME room with the main wall
sage green (2-1b38b2a3.webp) — the MAIN slider in the preview box,
white → coloured, because this tool applies paint to white walls.
Pair B is a second same-room pair: the vaulted living room with
white walls and a beige sofa (7-b62fedbe.webp) then the SAME room
with pale blue walls and a blue-grey sofa (8-f20dd223.webp) — the
second slider, white → coloured. The vaulted room has ONE shared
before (7) with FIVE colour variants (8, 9, 10, 11, 12): it is
presented as ONE slider (7→8) plus a colour picker strip and a
swatch row under it, never as five separate sliders reusing the same
before. The other 4 variants (9 warm beige, 10 sage green fireplace
wall, 11 mint fireplace wall + pink sofa, 12 red sofa + black railing
+ striped rug) are picker thumbnails and swatch dots only. Image 12
is a bolder restyle, not pure paint — the railing and rug change too
— and it is labelled honestly as such on the page. The remaining 4
are singles for the "More colour ideas to try" gallery: a terracotta
bedroom, a sage living room, a dark luxury kitchen, and a white-wall
living room. The six Colour Style tiles in the panel (Ocean Breeze,
Cozy Warmth, Fresh Nature, Urban Minimal, Soft Pastels, Bold
Contrast) each use one of the owner's images — no tile image was
invented. No two images are combined into a pair anywhere on this
page except the two verified pairs. The gallery and the variant list
are plain data lists (`USER_PAINT_EXAMPLES`,
`USER_PAINT_VAULTED_VARIANTS` in `core/workbench_interior.py`) — to
add a later owner image for this section, copy the file into
`static/img/tools/`, add a row here, and append a tuple to the list.
To swap an image, replace the file and keep the same filename. The
page layout follows the competitor screenshot the owner sent the
same day (controls left, big preview right, Preview/History tabs,
Paint Color Visualize dropdown, room-image upload, Select Area,
Colour Style tiles, reference-image upload, Generate at the panel
bottom, thumbnail strip + swatch row under the slider) in the site's
own green/white/black theme — the Generate button is green, not the
competitor's red; the "AI-Generated Result" pill above the slider is
gold as in the screenshot. No competitor text was copied: the
headline and copy are the site's own words.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** all twelve
images carried the same small white four-point sparkle mark in the
bottom-right corner (the AI-generation mark). The files in the tree
are CLEANED copies: the mark was removed with OpenCV `cv2.inpaint`
(Navier-Stokes, radius 5) over a star-shaped mask centred at the
mark — canonical centres 1344×756 → (1224, 636), 1152×864 →
(1033, 744). The mark sits a fixed ~120 px inset from the
bottom-right corner at every size. The zoom sheet confirmed the red
dot dead-centre on the star in all 12 images before cleaning. Saved
WebP quality 95, same dimensions. Each cleaned image was verified
visually (before/after corner sheets): the star is gone in all 12,
the room is untouched apart from the ~2,520 inpainted pixels, with
only a mild softening on two images where the star crossed a
textured edge (sage living room side-table edge, white living room
rug corner). The originals in `~/workspace/user/media_library/image/`
were never touched. If the owner later sends a fresh export without
the mark, it can replace the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-paint-living-white.webp | /features/material-color-swap | Centrepiece slider (before) — MAIN pair A, example-image modal | 1-8363f014.webp — living room + kitchen, cream/white walls, cream sectional, wood kitchen |
| user-paint-living-sage.webp | /features/material-color-swap | Centrepiece slider (after) — MAIN pair A, page hero/share image, example-image modal, Fresh Nature tile | 2-1b38b2a3.webp — the SAME room, main wall sage green |
| user-paint-bedroom-terracotta.webp | /features/material-color-swap | Colour-example gallery tile | 3-bfce21dc.webp — bedroom, terracotta/peach walls, white bed, white wardrobes |
| user-paint-living-sage-green.webp | /features/material-color-swap | Colour-example gallery tile | 4-6684e40a.webp — living room, pale sage green walls, dark green sofa |
| user-paint-kitchen-dark.webp | /features/material-color-swap | Colour-example gallery tile | 5-61d3e6ac.webp — luxury kitchen, dark wood + black marble, ocean view |
| user-paint-living-white-grey.webp | /features/material-color-swap | Colour-example gallery tile, Urban Minimal tile | 6-8507c92f.webp — living room, white walls, grey sofa, TV |
| user-paint-vaulted-white.webp | /features/material-color-swap | Second slider (before) — pair B, shared before for all five variants | 7-b62fedbe.webp — vaulted living room, white walls, fireplace, beige sofa |
| user-paint-vaulted-blue.webp | /features/material-color-swap | Second slider (after) — pair B, Ocean Breeze tile, variant strip thumb + swatch (selected) | 8-f20dd223.webp — the SAME room, walls pale blue, sofa/ottoman blue-grey |
| user-paint-vaulted-beige.webp | /features/material-color-swap | Cozy Warmth tile, variant strip thumb + swatch | 9-f9566e59.webp — the SAME vaulted room, warm cream/beige walls, tan sofa + tan ottoman, terracotta pillows |
| user-paint-vaulted-sage.webp | /features/material-color-swap | Variant strip thumb + swatch | 10-f44d8e35.webp — the SAME vaulted room, white walls, fireplace surround + built-ins deep sage green, sage sofa/ottoman |
| user-paint-vaulted-mint.webp | /features/material-color-swap | Soft Pastels tile, variant strip thumb + swatch | 11-3d255c0d.webp — the SAME vaulted room, white walls, fireplace surround + built-ins pale mint/aqua, pale pink sofa/ottoman |
| user-paint-vaulted-red.webp | /features/material-color-swap | Bold Contrast tile, variant strip thumb + swatch | 12-88bde476.webp — the SAME vaulted room, white walls, BLACK balcony railing, red sofa + red ottoman, black-and-white striped rug — a bolder restyle, not pure paint |

### K. Owner-supplied photos — Kitchen Design (24 Dec 2026, 22 images, FINAL)

The site owner supplied these twenty-two images himself on 24 Dec
2026 in three batches (6 kitchens + 6 lightings + 10 elements) for
the Kitchen Design section only. Source: owner-supplied, 24 Dec
2026. They are used ONLY on `/use/ai-kitchen-design` — nowhere else
on the site. **Count: one verified true before/after pair (2 images)
+ 4 single kitchens + 6 lighting picker thumbnails + 10 kitchen
elements modal tiles. No count is promised in the page copy.** The
one pair is a same-room pair — same walls, windows, layout and
viewpoint: the old dated oak kitchen with a beige tile backsplash
and a patterned floor (1-1f7e1e7e.webp) then the SAME kitchen
renovated — white shaker cabinets, white subway tile, gold faucet,
brass hood, wood floor (2-673d0279.webp) — the MAIN slider in the
preview box, old → renovated, because this tool remodels a kitchen.
The other 4 kitchens are singles for the "More kitchen ideas to
try" gallery: a modern white kitchen with a marble island, a
white/grey U-shaped kitchen, a dark charcoal kitchen, and a white
kitchen with gold handles. The 6 lighting images are the SAME living
room in six lightings — they are the Lighting picker modal thumbnails
only, never kitchen page images and never paired with any kitchen:
Natural Daylight (warm beige day), Cool White Office Light (light
grey day), Ambient Evening (warm evening, lamps on), Golden Hour
(golden sunlight), Directional Spotlight (moody, sunbeam shadow),
Warm Cozy Home (lamps on, cozy warm). The 10 elements images are
close-ups, one per tile, for the Kitchen Elements modal only:
Cabinetry, Countertop, Kitchen Island, Sink, Cooktop, Oven, Range
Hood, Refrigerator, Dishwasher, Plants. No two images are combined
into a pair anywhere on this page except the one verified pair. The
gallery and the two modal tile lists are plain data lists
(`USER_KITCHEN_EXAMPLES`, `USER_KITCHEN_LIGHTING_TILES`,
`USER_KITCHEN_ELEMENT_TILES` in `core/workbench_interior.py`) — to
add a later owner image for this section, copy the file into
`static/img/tools/`, add a row here, and append a tuple to the list.
To swap an image, replace the file and keep the same filename. The
page layout follows the three competitor screenshots the owner sent
the same day (main workbench, Kitchen Elements modal, Lighting
modal: controls left, big preview right, Preview/History tabs,
Material groups, Lighting + Kitchen Elements pickers, Additional
Information box, Generate at the panel bottom) in the site's own
green/white/black theme — the Generate and Confirm buttons are
green, not the competitor's red; the "AI-Generated Result" pill
above the slider is gold as in the screenshot. No competitor text
was copied: the headline and copy are the site's own words, and the
lighting subtitles are plain descriptions in our own words — the
competitor's Kelvin numbers were not copied.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** all
twenty-two images carried the same small white four-point sparkle
mark in the bottom-right corner (the AI-generation mark). The files
in the tree are CLEANED copies: the mark was removed with OpenCV
`cv2.inpaint` (Navier-Stokes, radius 5) over a star-shaped mask
centred at the mark — canonical centres 1344×756 → (1224, 636),
1152×864 → (1033, 744), 1024×1024 → (904, 904). The mark sits a
fixed ~120 px inset from the bottom-right corner at every size. The
zoom sheet confirmed the red dot dead-centre on the star in all 22
images before cleaning. Saved WebP quality 95, same dimensions.
Each cleaned image was verified visually (before/after corner
sheets): the star is gone in all 22, the room is untouched apart
from the ~2,520 inpainted pixels, with a mild softening on ten
images where the star crossed a hard edge (wood grain, marble or
tile — visible only on close inspection at 2–3× zoom, reads as
natural at site display size). The originals in
`~/workspace/user/media_library/image/` were never touched. If the
owner later sends a fresh export without the mark, it can replace
the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-kitchen-old-oak.webp | /use/ai-kitchen-design | Centrepiece slider (before) — MAIN pair, example-image modal | 1-1f7e1e7e.webp — old dated oak kitchen, beige tile backsplash, patterned floor |
| user-kitchen-renovated-white.webp | /use/ai-kitchen-design | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 2-673d0279.webp — the SAME kitchen renovated, white shaker cabinets, white subway tile, gold faucet, brass hood, wood floor |
| user-kitchen-modern-island.webp | /use/ai-kitchen-design | Example kitchen gallery tile | 3-04d26903.webp — modern white kitchen, marble island, black ovens, big window |
| user-kitchen-white-grey.webp | /use/ai-kitchen-design | Example kitchen gallery tile | 4-46013982.webp — white/grey U-shaped kitchen, stainless fridge, gas range |
| user-kitchen-dark.webp | /use/ai-kitchen-design | Example kitchen gallery tile | 5-5a2d6317.webp — dark charcoal kitchen, marble backsplash, steel hood |
| user-kitchen-white-gold.webp | /use/ai-kitchen-design | Example kitchen gallery tile | 6-65154932.webp — white kitchen, marble island, gold handles, double ovens |
| user-kitchen-light-daylight.webp | /use/ai-kitchen-design | Lighting modal tile (Natural Daylight) | 7-3f4b93cc.webp — the same living room, warm beige day |
| user-kitchen-light-cool-white.webp | /use/ai-kitchen-design | Lighting modal tile (Cool White Office Light) | 8-f0d51985.webp — the same living room, wall light grey/white |
| user-kitchen-light-evening.webp | /use/ai-kitchen-design | Lighting modal tile (Ambient Evening) | 9-09028bfc.webp — the same living room, evening, warm lamps on, dark window |
| user-kitchen-light-golden-hour.webp | /use/ai-kitchen-design | Lighting modal tile (Golden Hour) | 10-86380e59.webp — the same living room, warm golden sunlight streaming in |
| user-kitchen-light-spotlight.webp | /use/ai-kitchen-design | Lighting modal tile (Directional Spotlight) | 11-7f5f1c24.webp — the same living room, darker moody, strong sunbeam shadow |
| user-kitchen-light-cozy.webp | /use/ai-kitchen-design | Lighting modal tile (Warm Cozy Home) | 12-97d6915c.webp — the same living room, warm evening, table lamp + arc lamp both on |
| user-kitchen-element-cabinetry.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Cabinetry) | 1-50cdc14f.webp — light wood cabinets + marble backsplash, cutting board, bowls |
| user-kitchen-element-countertop.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Countertop) | 2-2dc8659e.webp — marble island countertop, black faucet, sink, bowl of lemons |
| user-kitchen-element-island.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Kitchen Island) | 3-91194aa1.webp — kitchen island, fluted wood front, 3 stools, big windows |
| user-kitchen-element-sink.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Sink) | 4-a13bf99f.webp — copper sink + gold faucet + herb pots on the windowsill |
| user-kitchen-element-cooktop.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Cooktop) | 5-44aa3614.webp — gas cooktop, cast iron skillets, flames |
| user-kitchen-element-oven.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Oven) | 6-f0bf51a1.webp — built-in oven, lit, wood cabinets |
| user-kitchen-element-hood.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Range Hood) | 7-15f08b12.webp — stainless range hood over dark tile backsplash, induction cooktop |
| user-kitchen-element-fridge.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Refrigerator) | 8-e451cf4e.webp — stainless side-by-side fridge in walnut cabinets |
| user-kitchen-element-dishwasher.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Dishwasher) | 9-d9c9d602.webp — open dishwasher, racks full of plates, bowls and glasses |
| user-kitchen-element-plants.webp | /use/ai-kitchen-design | Kitchen Elements modal tile (Plants) | 10-c870f954.webp — green pothos plant in a pot on a kitchen windowsill |

### L. Owner-supplied photos — Living Room Design (24 Dec 2026, 15 images, FINAL)

The site owner supplied these fifteen images himself on 24 Dec
2026 in two batches (6 living rooms + 9 style tiles) for the Living
Room Design section only. Source: owner-supplied, 24 Dec 2026. They
are used ONLY on `/features/tools/living-room-design` — nowhere else
on the site. **Count: one verified true before/after pair (2 images)
+ 3 single living rooms + 9 Living Room Style grid tiles. No count
is promised in the page copy.** The one pair is a same-room pair —
same walls, windows, layout and viewpoint: the empty old living room
with striped wallpaper, brown carpet and a bare bulb
(5-ee1cd8a4.webp) then the SAME room renovated — white walls, wood
floor, beige sofa, gallery wall, bubble chandelier, plants
(6-2ec8871d.webp) — the MAIN slider in the preview box, empty →
renovated, because this tool restyles a living room. The 3 singles
are the "More living rooms to try" gallery: a bright modern living
room with a white sectional, a grey sofa + armchair living room, and
an elegant cream living room. The 9 style tiles are one per style,
in the screenshot's grid order — Modern (beige sofa, abstract art,
wood panel wall), Scandinavian (grey sofa, wood armchair, floor lamp,
plants), Minimalist (grey sofa, marble coffee table, wood panel
wall), Industrial (concrete walls, leather Chesterfield, Edison
bulbs), Bohemian (mustard sofa, macramé, plants, rattan, patterned
rug), Luxury (blue curved sofa, green marble wall, gold, chandelier),
New Chinese (dark wood, lantern, mountain painting, bonsai, tea
set), European (red velvet sofa, chandelier, portraits, bookcase),
Mediterranean (white plaster walls, arches, olive tree, blue
cushions). No two images are combined into a pair anywhere on this
page except the one verified pair. The gallery and the style tile
list are plain data lists (`USER_LIVING_EXAMPLES`,
`USER_LIVING_STYLE_TILES` in `core/workbench_interior.py`) — to add
a later owner image for this section, copy the file into
`static/img/tools/`, add a row here, and append a tuple to the list.
To swap an image, replace the file and keep the same filename. The
page layout follows the competitor screenshot the owner sent the same
day (Living Room Design workbench: tool dropdown, upload box,
floor-plan link, 3×3 Living Room Style grid, Preview/History tabs,
big before/after slider) in the site's own green/white/black theme —
the Generate button is green, not the competitor's red; the
"AI-Generated Result" pill above the slider is gold as in the
screenshot. No competitor text was copied: the headline and copy are
the site's own words.

**Duplicate dropped:** a sixteenth supplied image, 3-a70df8fb.webp
(luxury living room, blue curved sofa, green marble wall, gold,
chandelier), shows the SAME room as the Luxury style tile
(6-def6ed61.webp) from a different angle — same sofa, same marble
wall, same rug, same TV wall. It was cleaned with the same pass but
is deliberately NOT in the tree and NOT on the page: no room appears
twice on the page, so the Luxury tile carries that room alone.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** all fifteen
images carried the same small white four-point sparkle mark in the
bottom-right corner (the AI-generation mark). The files in the tree
are CLEANED copies: the mark was removed with OpenCV `cv2.inpaint`
(Navier-Stokes, radius 5) over a star-shaped mask centred at the
mark — canonical centres 1344×756 → (1224, 636), 1248×832 →
(1128, 712), 1024×1024 → (904, 904). The mark sits a fixed ~120 px
inset from the bottom-right corner at every size. The zoom sheet
confirmed the red dot dead-centre on the star in all 15 images
before cleaning. Saved WebP quality 95, same dimensions. Each
cleaned image was verified visually (before/after corner sheets):
the star is gone in all 15, the room is untouched apart from the
~2,520 inpainted pixels, with a mild softening on ten images
where the star crossed a hard edge (wood grain, marble, tile or a
patterned rug — visible only on close inspection at 2–3× zoom,
reads as natural at site display size). The originals in
`~/workspace/user/media_library/image/` were never touched. If the
owner later sends a fresh export without the mark, it can replace
the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-living-empty-old.webp | /features/tools/living-room-design | Centrepiece slider (before) — MAIN pair, example-image modal | 5-ee1cd8a4.webp — empty old living room, striped wallpaper, brown carpet, bare bulb, small table, window |
| user-living-renovated.webp | /features/tools/living-room-design | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 6-2ec8871d.webp — the SAME room renovated, white walls, wood floor, beige sofa, gallery wall, bubble chandelier, plants |
| user-living-modern-white.webp | /features/tools/living-room-design | Example living-room gallery tile | 1-386e4eaf.webp — bright modern living room, white sectional, wood coffee table, big grid window |
| user-living-grey-sofa.webp | /features/tools/living-room-design | Example living-room gallery tile | 2-f2cb1584.webp — grey sofa + armchair living room, white walls, plants, laptop on table |
| user-living-elegant-cream.webp | /features/tools/living-room-design | Example living-room gallery tile | 4-0ae7bdf7.webp — elegant living room, cream sofa, dark wood, chandelier, heavy curtains |
| user-living-style-modern.webp | /features/tools/living-room-design | Living Room Style tile (Modern, default) | 3-586b4354.webp — beige sofa, abstract art, wood panel wall |
| user-living-style-scandinavian.webp | /features/tools/living-room-design | Living Room Style tile (Scandinavian) | 2-4e641411.webp — grey sofa, wood armchair, floor lamp, blue abstract art, plants |
| user-living-style-minimalist.webp | /features/tools/living-room-design | Living Room Style tile (Minimalist) | 1-9ec9ace0.webp — grey sofa, marble coffee table, wood panel wall, abstract art |
| user-living-style-industrial.webp | /features/tools/living-room-design | Living Room Style tile (Industrial) | 4-4bb522d6.webp — concrete walls, leather Chesterfield, Edison bulbs |
| user-living-style-bohemian.webp | /features/tools/living-room-design | Living Room Style tile (Bohemian) | 5-dcb3eb62.webp — mustard sofa, macramé, plants, rattan, patterned rug |
| user-living-style-luxury.webp | /features/tools/living-room-design | Living Room Style tile (Luxury) | 6-def6ed61.webp — blue curved sofa, green marble wall, gold, chandelier |
| user-living-style-new-chinese.webp | /features/tools/living-room-design | Living Room Style tile (New Chinese) | 7-90aa7bda.webp — dark wood, lantern, mountain painting, bonsai, tea set |
| user-living-style-european.webp | /features/tools/living-room-design | Living Room Style tile (European) | 8-c09c07c2.webp — red velvet sofa, chandelier, portraits, bookcase |
| user-living-style-mediterranean.webp | /features/tools/living-room-design | Living Room Style tile (Mediterranean) | 9-390873c6.webp — white plaster walls, arches, olive tree, blue cushions |

### M. Owner-supplied photos — Bedroom Design (24 Dec 2026, 7 images, FINAL)

The site owner supplied these seven images himself on 24 Dec 2026
in one batch for the Bedroom Design section only. Source:
owner-supplied, 24 Dec 2026. They are used ONLY on
`/use/ai-bedroom-design` — nowhere else on the site. **Count: one
verified true before/after pair (2 images) + 5 single bedrooms. No
count is promised in the page copy.** The one pair is a same-room
pair — same walls, windows, layout and viewpoint: the empty old
bedroom with peeling floral wallpaper, a bare bulb and a dirty
carpet (1-ecfbbd16.webp) then the SAME room renovated — beige walls,
bed, nightstands, plants, curtains (2-7972b840.webp) — the MAIN
slider in the preview box, empty → renovated, because this tool
restyles a bedroom. The 5 singles are the "More bedrooms to try"
gallery: a messy kids bedroom (unmade bed, clothes on the floor),
a Japandi bedroom (shoji screens, tatami, low wood bed), a beige
bedroom (upholstered bed, armchair, big window), a modern night
bedroom (blue panel wall, city view, pendant lamp), and a
minimalist bedroom (beige, window seat, track lighting). No two
images are combined into a pair anywhere on this page except the
one verified pair. The gallery is a plain data list
(`USER_BEDROOM_EXAMPLES` in `core/workbench_interior.py`) — to add
a later owner image for this section, copy the file into
`static/img/tools/`, add a row here, and append a tuple to the
list. To swap an image, replace the file and keep the same
filename. The page layout follows the competitor screenshot the
owner sent the same day (Bedroom Design workbench: tool dropdown,
upload box, floor-plan link, Design Style dropdown, Additional
Information box, Preview/History tabs, big before/after slider) in
the site's own green/white/black theme — the Generate button is
green, not the competitor's red; the "AI-Generated Result" pill
above the slider is gold as in the screenshot. No competitor text
was copied: the headline and copy are the site's own words, and the
Additional Information placeholder is our own wording in the same
spirit.

**Watermark — REMOVED with a cleaner (24 Dec 2026):** all seven
images carried the same small white four-point sparkle mark in the
bottom-right corner (the AI-generation mark). The files in the tree
are CLEANED copies: the mark was removed with OpenCV `cv2.inpaint`
(Navier-Stokes, radius 5) over a star-shaped mask centred at the
mark — canonical centres 1344×756 → (1224, 636), 1248×832 →
(1128, 712), 1024×1024 → (904, 904). The mark sits a fixed ~120 px
inset from the bottom-right corner at every size. The zoom sheet
confirmed the red dot dead-centre on the star in all 7 images
before cleaning. Saved WebP quality 95, same dimensions. Each
cleaned image was verified visually (before/after corner sheets):
the star is gone in all 7, the room is untouched apart from the
~2,520 inpainted pixels, with a mild softening on six images where
the star crossed a hard edge (skirting board, rug, tatami mat or
wood floor — visible only on close inspection at 2–3× zoom, reads
as natural at site display size). The originals in
`~/workspace/user/media_library/image/` were never touched. If the
owner later sends a fresh export without the mark, it can replace
the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-bedroom-empty-old.webp | /use/ai-bedroom-design | Centrepiece slider (before) — MAIN pair, example-image modal | 1-ecfbbd16.webp — empty old bedroom, peeling floral wallpaper, bare bulb, dirty carpet, door left, window |
| user-bedroom-renovated.webp | /use/ai-bedroom-design | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 2-7972b840.webp — the SAME room renovated, beige walls, bed, nightstands, plants, curtains |
| user-bedroom-messy-kids.webp | /use/ai-bedroom-design | Example bedroom gallery tile | 3-ae776dd7.webp — messy kids bedroom, unmade bed, clothes on the floor, doll on the shelf |
| user-bedroom-japandi.webp | /use/ai-bedroom-design | Example bedroom gallery tile | 4-ce6a4744.webp — Japandi bedroom, shoji screens, tatami, low wood bed |
| user-bedroom-beige.webp | /use/ai-bedroom-design | Example bedroom gallery tile | 5-a0789773.webp — beige bedroom, upholstered bed, armchair, big window |
| user-bedroom-night-blue.webp | /use/ai-bedroom-design | Example bedroom gallery tile | 6-231ae97d.webp — modern night bedroom, blue panel wall, city view, pendant lamp |
| user-bedroom-minimalist.webp | /use/ai-bedroom-design | Example bedroom gallery tile | 7-e001b4b7.webp — minimalist bedroom, beige, window seat, track lighting |

### N. Owner-supplied photos — Bathroom Design (24 Dec 2026, 12 images)

The site owner supplied these twelve images himself on 24 Dec 2026
in two batches for the Bathroom Design section only. Source:
owner-supplied, 24 Dec 2026. They are used ONLY on
`/use/ai-bathroom-design` — nowhere else on the site. **Count: one
verified true before/after pair (2 images) + 4 single bathrooms +
6 Bathroom Elements modal tiles. No count is promised in the page
copy.** The one pair is a same-room pair — same walls, windows,
layout and viewpoint: the empty old bathroom with pink and cream
checkerboard tiles, a bare bulb, exposed pipes and a dirty floor
(1-24ce590a.webp) then the SAME room renovated — white marble, glass
shower, freestanding tub, wood vanity, round mirror
(2-308b468c.webp) — the MAIN slider in the preview box, old →
renovated, because this tool remodels a bathroom. The 4 singles are
the "More bathrooms to try" gallery below the workbench: a tile and
finish swatch flat lay (beige, tan, grey and blue mosaic tiles), a
2×2 collage of four bathroom styles (dark slate shower, bright double
vanity, white bathroom, plant-filled bathroom), a compact bathroom
with a glass shower, wall-hung toilet, washer-dryer and shelving,
and a modern white shower room with a glass shower and digital
controls. The 6 elements are the Bathroom Elements modal tiles only
(Bathtub, Shower, Toilet, Sink, Mirror, Towel Rack — one
owner-supplied close-up each, in the target screenshot's tile
order) — never before/after pairs, never scroll-up singles. The
Lighting modal reuses the kitchen's six living-room lighting
thumbnails (`USER_KITCHEN_LIGHTING_TILES`) — the owner confirmed the
same thumbnails are used in both the kitchen and the bathroom
Lighting modals and sent no new lighting images, so no new lighting
files were added for this section.

All twelve images carried the same small white four-point sparkle
mark in the bottom-right corner (the AI-generation mark). The owner
had already decided on the cabinet pass that the mark is REMOVED
with a cleaner tool — crop or hide under pills/chips was explicitly
rejected. The mark was removed with OpenCV `cv2.inpaint`
(Navier-Stokes, radius 5) over a star-shaped mask centred at the
mark — canonical centres 1344×756 → (1224, 636), 1248×832 →
(1128, 712), 1024×1024 → (904, 904). The mark sits a fixed ~120 px
inset from the bottom-right corner at every size. The zoom sheet
confirmed the red dot dead-centre on the star in all 12 images
before cleaning. Saved WebP quality 95, same dimensions. Each
cleaned image was verified visually (before/after corner sheets):
the star is gone in all 12, the room is untouched apart from the
~2,520 inpainted pixels, with a mild softening on eight images where
the star crossed a hard edge (tile grout, wood grain, stool leg,
countertop edge, glass panel edge, leaves — visible only on close
inspection at 2–3× zoom, reads as natural at site display size).
The other four are clean with no visible softening: tile swatches
(plain wall), modern shower (plain floor tiles), toilet (plain
floor), towel rack (plain tub). The originals in
`~/workspace/user/media_library/image/` were never touched. If the
owner later sends a fresh export without the mark, it can replace
the cleaned file under the same filename.

| File (static/img/tools/) | Page | Use on the page | Supplied as |
|---|---|---|---|
| user-bathroom-old-pink.webp | /use/ai-bathroom-design | Centrepiece slider (before) — MAIN pair, example-image modal | 1-24ce590a.webp — empty old bathroom, pink and cream checkerboard tiles, bare bulb, exposed pipes, dirty floor, window centre of the far wall |
| user-bathroom-renovated-marble.webp | /use/ai-bathroom-design | Centrepiece slider (after) — MAIN pair, page hero/share image, example-image modal | 2-308b468c.webp — the SAME room renovated, white marble, glass shower, freestanding tub, wood vanity, round mirror |
| user-bathroom-tile-swatches.webp | /use/ai-bathroom-design | Example bathroom gallery tile | 3-de7f41ea.webp — tile and finish swatch flat lay, beige, tan, grey and blue mosaic tiles on white |
| user-bathroom-styles-collage.webp | /use/ai-bathroom-design | Example bathroom gallery tile | 4-38308299.webp — 2×2 collage of four bathrooms: dark slate shower, bright double vanity, white bathroom, plant-filled bathroom |
| user-bathroom-compact-laundry.webp | /use/ai-bathroom-design | Example bathroom gallery tile | 5-88b38774.webp — compact bathroom, glass shower, wall-hung toilet, washer-dryer and shelving |
| user-bathroom-modern-shower.webp | /use/ai-bathroom-design | Example bathroom gallery tile | 6-b39faa9e.webp — modern white shower room, glass shower, digital controls, vanity |
| user-bathroom-element-bathtub.webp | /use/ai-bathroom-design | Bathroom Elements modal tile (multi-pick) | 1-32a7fd17.webp — freestanding bathtub by big windows, plants, city view |
| user-bathroom-element-shower.webp | /use/ai-bathroom-design | Bathroom Elements modal tile (multi-pick) | 2-1004b670.webp — walk-in shower, wood tile, rain head running, towel rail |
| user-bathroom-element-toilet.webp | /use/ai-bathroom-design | Bathroom Elements modal tile (multi-pick) | 3-dc8581c0.webp — wall-hung white toilet, grey tiles |
| user-bathroom-element-sink.webp | /use/ai-bathroom-design | Bathroom Elements modal tile (multi-pick) | 4-a43c0eb7.webp — rectangular vessel sink, gold faucet, dark slate tiles, candle |
| user-bathroom-element-mirror.webp | /use/ai-bathroom-design | Bathroom Elements modal tile (multi-pick) | 5-cb450526.webp — double walnut vanity, two vessel sinks, big backlit mirror |
| user-bathroom-element-towel-rack.webp | /use/ai-bathroom-design | Bathroom Elements modal tile (multi-pick) | 6-63335124.webp — heated towel rack, copper and brass rails, blue and green towels, plant, tub edge |
