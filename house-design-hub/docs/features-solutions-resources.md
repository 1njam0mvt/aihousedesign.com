# Features, Solutions and Resources verification

The master-plan PDF was used as reference material. The original 69-route list in the pasted request returns HTTP 200, including the existing home, designer, gallery and legal pages.

## Verification

- Flask test client checked 159 public section and guide paths, 267 internal link destinations and fragments, 40 original photo studio links and their prefilled requests, and 12 distinct catalogue examples.
- Edge checked mouse and touch menus, comparison input and visible image, filtering, and layout at 390 and 1440 CSS px.
- Before restoration of the original shared site styles, mobile Lighthouse on /features/interior-design scored 95 performance, 100 accessibility and 100 SEO. CLS was 0 and LCP was about 2.52 seconds.
- The requested core routes return 200. Section trailing slashes redirect to the no-slash URL. Guide mirrors point to the earlier canonical articles and are left out of the sitemap to avoid submitting duplicates.
- Comparisons use public product pages from [AiHouse](https://www.aihouse.com/global), [HomeDesignsAI](https://homedesigns.ai/), [Archiagent](https://www.archiagent.ai/ai-house-design) and [Planner 5D](https://planner5d.com/use/ai-interior-design). No competitor media is embedded.

## Product and content gaps

- Plan Studio supports in-place move and paint commands, undo, a door-swing and furniture clearance overlay, and shared viewer/editor links with revision history. The geometry checks cover the drawn marks and user clearance target. They do not check code compliance or complete travel paths.
- Shared workspaces need a reachable production Postgres configured via `DATABASE_URL`. The existing production challenge page returned HTTP 503. Shared-project creation, revision history, authorization and concurrent-edit rejection were checked against a database substitute. Live storage remains unverified.
- The documented alternatives for 8K renders, custom video generation, retailer inventory search, AI scanning, seamless texture generation and automatic quantity exports are unchanged.
- Free public access remains the documented pricing model. The login, signup and app entry routes explain guest access and link to the designer. Paid tiers, checkout, credits and account authentication would require separate product specifications.
- Interior Design now includes a measured living-room example, six design decisions, practical prompts, material guidance and a review checklist. Other pages have original workflow copy and do not all reach the requested word counts or have distinct six-question FAQs, original matched pairs, or bespoke export settings. No customer testimonials or customer case studies were fabricated.
- The photo form connects to the existing server-side Pollinations integration. The acceptance checks verified routing and prefill without sending a photo or using provider credits.

## Image manifest

The generated before/after pairs are split from original diptychs. Responsive variants use WebP and the full-size fallback uses JPEG. Export sizing does not add source detail. Other pages use existing site visuals.

| Asset | Dimensions | Bytes |
| --- | --- | ---: |
| exterior-design-after-1200.webp | 1200 ? 800 | 157,046 |
| exterior-design-after-1920.webp | 1920 ? 1280 | 263,440 |
| exterior-design-after-2400.jpg | 2400 ? 1600 | 335,218 |
| exterior-design-after-2400.webp | 2400 ? 1600 | 332,258 |
| exterior-design-after-480.webp | 480 ? 320 | 33,888 |
| exterior-design-after-768.webp | 768 ? 512 | 80,812 |
| exterior-design-before-1200.webp | 1200 ? 800 | 189,744 |
| exterior-design-before-1920.webp | 1920 ? 1280 | 319,758 |
| exterior-design-before-2400.jpg | 2400 ? 1600 | 316,455 |
| exterior-design-before-2400.webp | 2400 ? 1600 | 241,486 |
| exterior-design-before-480.webp | 480 ? 320 | 37,862 |
| exterior-design-before-768.webp | 768 ? 512 | 95,306 |
| image-enhancement-after-1200.webp | 1200 ? 800 | 133,518 |
| image-enhancement-after-1920.webp | 1920 ? 1280 | 216,906 |
| image-enhancement-after-2400.jpg | 2400 ? 1600 | 344,284 |
| image-enhancement-after-2400.webp | 2400 ? 1600 | 273,236 |
| image-enhancement-after-480.webp | 480 ? 320 | 26,560 |
| image-enhancement-after-768.webp | 768 ? 512 | 66,128 |
| image-enhancement-before-1200.webp | 1200 ? 800 | 28,862 |
| image-enhancement-before-1920.webp | 1920 ? 1280 | 52,350 |
| image-enhancement-before-2400.jpg | 2400 ? 1600 | 143,801 |
| image-enhancement-before-2400.webp | 2400 ? 1600 | 68,542 |
| image-enhancement-before-480.webp | 480 ? 320 | 9,994 |
| image-enhancement-before-768.webp | 768 ? 512 | 17,086 |
| interior-design-after-1200.webp | 1200 ? 800 | 88,214 |
| interior-design-after-1920.webp | 1920 ? 1280 | 150,312 |
| interior-design-after-2400.jpg | 2400 ? 1600 | 301,891 |
| interior-design-after-2400.webp | 2400 ? 1600 | 195,462 |
| interior-design-after-480.webp | 480 ? 320 | 18,128 |
| interior-design-after-768.webp | 768 ? 512 | 45,464 |
| interior-design-before-1200.webp | 1200 ? 800 | 31,418 |
| interior-design-before-1920.webp | 1920 ? 1280 | 57,126 |
| interior-design-before-2400.jpg | 2400 ? 1600 | 185,727 |
| interior-design-before-2400.webp | 2400 ? 1600 | 77,688 |
| interior-design-before-480.webp | 480 ? 320 | 6,678 |
| interior-design-before-768.webp | 768 ? 512 | 15,728 |
| preview-default.jpg | 1200 ? 630 | 166,440 |
| preview-exterior-design.jpg | 1200 ? 630 | 151,150 |
| preview-garden.jpg | 1200 ? 630 | 131,529 |
| preview-house.jpg | 1200 ? 630 | 112,246 |
| preview-image-enhancement.jpg | 1200 ? 630 | 135,147 |
| preview-interior-design.jpg | 1200 ? 630 | 100,345 |
| preview-model.jpg | 1200 ? 630 | 66,022 |
| preview-plan.jpg | 1200 ? 630 | 116,554 |
| preview-room.jpg | 1200 ? 630 | 79,652 |

Used on interior design, virtual staging, exterior design and image enhancement. The hero markup provides descriptive alternative text and reserves image dimensions. The asset library includes 1200 ? 630 social previews.

## Route inventory

### About

- `/about`

### App

- `/app`

### Features

- `/features`
- `/features/3d-video-walkthrough`
- `/features/ai-house-design`
- `/features/chat-edit-design`
- `/features/custom-texture-material`
- `/features/declutter-empty-room`
- `/features/exterior-design`
- `/features/floor-plan-editor`
- `/features/floor-plan-generator`
- `/features/floor-plan-to-3d`
- `/features/furniture-finder-shopping`
- `/features/garden-landscape-design`
- `/features/image-enhancement`
- `/features/image-to-cad`
- `/features/interior-design`
- `/features/layout-self-audit`
- `/features/material-color-swap`
- `/features/moodboard`
- `/features/photoreal-render`
- `/features/project-space-collaboration`
- `/features/quantity-takeoff-shopping-list`
- `/features/room-planner`
- `/features/room-scan-to-plan`
- `/features/sketch-to-floor-plan`
- `/features/sketch-to-render`
- `/features/tools/backyard-design`
- `/features/tools/bathroom-design`
- `/features/tools/bedroom-design`
- `/features/tools/ceiling-design`
- `/features/tools/classroom-design`
- `/features/tools/deck-design`
- `/features/tools/door-and-window-design`
- `/features/tools/elevation-to-render`
- `/features/tools/exterior-paint`
- `/features/tools/flooring-design`
- `/features/tools/furniture-generator`
- `/features/tools/furniture-removal`
- `/features/tools/furniture-replacement`
- `/features/tools/furniture-visualizer`
- `/features/tools/garden-planner`
- `/features/tools/gym-design`
- `/features/tools/holiday-decor`
- `/features/tools/home-addition`
- `/features/tools/home-decor-ideas`
- `/features/tools/house-exterior`
- `/features/tools/interior-paint`
- `/features/tools/interior-style-transfer`
- `/features/tools/kids-room-design`
- `/features/tools/kitchen-design`
- `/features/tools/landscape-design`
- `/features/tools/laundry-room-design`
- `/features/tools/living-room-design`
- `/features/tools/office-design`
- `/features/tools/patio-design`
- `/features/tools/photo-enhancer`
- `/features/tools/restaurant-design`
- `/features/tools/room-cleaner`
- `/features/tools/room-design-concept`
- `/features/tools/room-perspective`
- `/features/tools/sketch-to-render`
- `/features/tools/storefront-design`
- `/features/tools/virtual-staging`
- `/features/tools/wall-and-ceiling-design`
- `/features/tools/wall-design`
- `/features/tools/window-design`
- `/features/virtual-staging`

### Login

- `/login`

### Pricing

- `/pricing`

### Resources

- `/resources`
- `/resources/api-docs`
- `/resources/blog`
- `/resources/blog/budget-a-first-remodel`
- `/resources/blog/check-kitchen-island-clearances`
- `/resources/blog/choose-a-roof-for-your-concept`
- `/resources/blog/choose-a-room-colour-palette`
- `/resources/blog/lay-out-a-two-storey-house`
- `/resources/blog/measure-before-buying-a-sofa`
- `/resources/blog/plan-a-shaded-porch`
- `/resources/blog/plan-a-small-apartment`
- `/resources/blog/plan-outdoor-seating`
- `/resources/blog/prepare-a-photo-for-ai-editing`
- `/resources/blog/refresh-a-rental-living-room`
- `/resources/blog/share-a-floor-plan-for-review`
- `/resources/case-studies`
- `/resources/community-gallery`
- `/resources/comparisons`
- `/resources/comparisons/vs-aihouse`
- `/resources/comparisons/vs-archiagent`
- `/resources/comparisons/vs-homedesignsai`
- `/resources/comparisons/vs-planner-5d`
- `/resources/cost-calculators`
- `/resources/dimension-clearance-guides`
- `/resources/faq`
- `/resources/floor-plan-examples`
- `/resources/glossary`
- `/resources/guides`
- `/resources/guides/3d-house-design-ai`
- `/resources/guides/ai-home-exterior-design`
- `/resources/guides/ai-house-design-vs-architect`
- `/resources/guides/ai-house-maker`
- `/resources/guides/elevation-design`
- `/resources/guides/exterior-landscape`
- `/resources/guides/floor-plan-creator`
- `/resources/guides/free-ai-house-design`
- `/resources/guides/free-ai-house-design-generator-checklist`
- `/resources/guides/how-much-does-ai-house-design-cost`
- `/resources/guides/how-to-design-a-house-with-ai`
- `/resources/guides/how-to-make-a-3d-picture-of-your-house`
- `/resources/guides/indian-village-house-design`
- `/resources/guides/languages`
- `/resources/guides/modern-houses-design`
- `/resources/guides/passive-houses-design`
- `/resources/guides/prompts-for-ai-house-design`
- `/resources/guides/small-houses-design`
- `/resources/guides/software-architects-use`
- `/resources/guides/video-planning`
- `/resources/guides/visualization`
- `/resources/prompt-library`
- `/resources/roof-elevation-guides`
- `/resources/room-ideas`
- `/resources/room-ideas/backyard`
- `/resources/room-ideas/balcony`
- `/resources/room-ideas/bathroom`
- `/resources/room-ideas/bedroom`
- `/resources/room-ideas/closet`
- `/resources/room-ideas/kids-room`
- `/resources/room-ideas/kitchen`
- `/resources/room-ideas/living-room`
- `/resources/room-ideas/office`
- `/resources/room-ideas/pooja-room`
- `/resources/style-library`
- `/resources/style-library/boho`
- `/resources/style-library/coastal`
- `/resources/style-library/industrial`
- `/resources/style-library/japandi`
- `/resources/style-library/minimalist`
- `/resources/style-library/modern`
- `/resources/style-library/scandinavian`
- `/resources/style-library/traditional`
- `/resources/templates`

### Signup

- `/signup`

### Solutions

- `/solutions`
- `/solutions/architects`
- `/solutions/design-enthusiasts`
- `/solutions/furniture-retailers`
- `/solutions/home-builders-renovators`
- `/solutions/homeowners`
- `/solutions/interior-designers`
- `/solutions/landscapers`
- `/solutions/property-developers`
- `/solutions/real-estate-agents`
- `/solutions/renters`
- `/solutions/self-builders`

### Use

- `/use/ai-backyard-design`
- `/use/ai-bathroom-design`
- `/use/ai-bedroom-design`
- `/use/ai-closet-design`
- `/use/ai-kitchen-design`
- `/use/ai-living-room-design`
- `/use/ai-office-design`

### Redirects

- `/features/tools/furniture-design` ? `/features/tools/furniture-generator`
- `/resources/comparisons/vs-planner5d` ? `/resources/comparisons/vs-planner-5d`
- `/resources/room-ideas/home-office` ? `/resources/room-ideas/office`
- `/use/ai-house-design` ? `/features/ai-house-design`
- `/use/ai-interior-design` ? `/features/interior-design`
