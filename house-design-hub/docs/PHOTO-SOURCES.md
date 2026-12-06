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
