"""SEO topic collections built from the keyword research list."""

TOPICS = [
    dict(slug="village-house-design", title="Village House Design", filt=dict(styles={"village", "assam", "lowcost"}),
         keywords="village house design, normal village house design, indian normal village house design, house design photo in village, village simple single floor house design",
         blurb="Simple, airy and affordable village homes with verandahs, store rooms and pooja space, planned for Indian plots."),
    dict(slug="low-cost-village-house-design", title="Low Cost Village House Design", filt=dict(styles={"lowcost", "village"}, max_cost=1200000),
         keywords="low cost village house design, low cost simple village house design picture, budget house design",
         blurb="Budget-friendly layouts that keep construction cost down without losing ventilation or storage."),
    dict(slug="single-floor-house-design", title="Single Floor House Design", filt=dict(floors=1),
         keywords="single floor house design, simple single floor house design, modern single floor house design",
         blurb="Ground-floor-only plans: easy to build, easy to extend, and friendly for every age."),
    dict(slug="assam-type-house-design", title="Assam Type House Design", filt=dict(styles={"assam"}),
         keywords="assam type house design, northeast house design, assam type house plan",
         blurb="Assam-type homes with sloped roofs, verandahs and well ventilated rooms suited to a humid, rainy climate."),
    dict(slug="duplex-house-design", title="Duplex House Design", filt=dict(styles={"duplex"}),
         keywords="duplex house design, double floor house design, two storey house plan",
         blurb="Two-storey duplex plans that fit more rooms onto a small plot."),
    dict(slug="modern-house-design", title="Modern House Design", filt=dict(styles={"modern", "contemporary", "minimalist"}),
         keywords="modern house design, modern minimalist house design, contemporary house design",
         blurb="Clean lines, flat or shed roofs and open living areas."),
    dict(slug="small-house-design", title="Small House Design", filt=dict(styles={"compact", "loft", "lowcost", "minimalist"}, max_area=1100),
         keywords="small house design, simple house design, modern loft house design for small spaces",
         blurb="Compact homes that use every square foot well."),
    dict(slug="minimalist-house-design", title="Minimalist House Design", filt=dict(styles={"minimalist"}),
         keywords="minimalist house design, modern minimalist house design features",
         blurb="Calm, uncluttered homes with simple geometry."),
    dict(slug="passive-house-design", title="Passive House Design", filt=dict(styles={"passive"}),
         keywords="passive house design, eco house design, energy efficient house design",
         blurb="Energy-efficient homes that stay comfortable with less cooling and lighting."),
    dict(slug="3d-house-design", title="3D House Design", filt=dict(),
         keywords="3d house design, 3d house plan, 3d home design, 4d house design",
         blurb="Every design here can be rotated in 3D and played as a 4D construction and day-night timeline."),
    dict(slug="house-design-plan", title="House Design Plans", filt=dict(),
         keywords="house design plan, house design ideas, dream house design, house design photo",
         blurb="Browse thousands of 2D floor plans with room sizes and cost estimates."),
    dict(slug="farmhouse-design", title="Farmhouse Design", filt=dict(styles={"farmhouse"}),
         keywords="farmhouse design, farm house design, farmhouse house plan, farm house plan, farmhouse floor plan",
         blurb="Spread-out country homes with deep verandahs, big family rooms and space for a garden or a small farm."),
    dict(slug="villa-design", title="Villa Design", filt=dict(styles={"villa"}),
         keywords="villa design, villa house plan, modern villa design, luxury villa design, villa floor plan",
         blurb="Generous villas with large living areas, master suites and room for a pool or a landscaped garden."),
    dict(slug="bungalow-design", title="Bungalow Design", filt=dict(styles={"bungalow"}),
         keywords="bungalow design, bungalow house plan, bungalow floor plan, bungalow house design",
         blurb="Low-rise bungalow plans with wide frontage, a covered porch and rooms laid out around a central living space."),
    dict(slug="mansion-design", title="Mansion Design", filt=dict(styles={"mansion"}),
         keywords="mansion design, mansion house plan, luxury house design, big house design, mansion floor plan",
         blurb="Large luxury homes with multiple bedroom suites, formal living areas and high-end finishes."),
    dict(slug="traditional-house-design", title="Traditional House Design", filt=dict(styles={"traditional"}),
         keywords="traditional house design, traditional house plan, indian traditional house design, traditional home design",
         blurb="Classic homes with sloped roofs, verandahs, pooja rooms and courtyards that follow familiar Indian layouts."),
    dict(slug="contemporary-house-design", title="Contemporary House Design", filt=dict(styles={"contemporary"}),
         keywords="contemporary house design, contemporary house plan, modern contemporary home design",
         blurb="Fresh, current designs with open plans, big windows and mixed materials."),
    dict(slug="2-bhk-house-design", title="2 BHK House Design", filt=dict(beds=2),
         keywords="2 bhk house design, 2 bhk house plan, 2 bedroom house design, 2 bhk floor plan, 2 bhk home design",
         blurb="Two-bedroom plans with living room, kitchen and bathrooms, from compact homes to roomy family layouts."),
    dict(slug="3-bhk-house-design", title="3 BHK House Design", filt=dict(beds=3),
         keywords="3 bhk house design, 3 bhk house plan, 3 bedroom house design, 3 bhk floor plan, 3 bhk home design",
         blurb="Three-bedroom plans for growing families, with a master bedroom, shared bathrooms and living areas."),
    dict(slug="4-bhk-house-design", title="4 BHK House Design", filt=dict(beds=4),
         keywords="4 bhk house design, 4 bhk house plan, 4 bedroom house design, 4 bhk floor plan",
         blurb="Four-bedroom homes with space for guests, a study or a joint family."),
    dict(slug="20x30-house-design", title="20x30 House Design", filt=dict(plot=(20, 30)),
         keywords="20x30 house design, 20x30 house plan, 20 by 30 house plan, 600 sq ft house design",
         blurb="Plans for a 20 by 30 ft plot (600 sq ft) that make every square foot count."),
    dict(slug="30x40-house-design", title="30x40 House Design", filt=dict(plot=(30, 40)),
         keywords="30x40 house design, 30x40 house plan, 30 by 40 house plan, 1200 sq ft house design, 30x40 floor plan",
         blurb="Plans for a 30 by 40 ft plot (1,200 sq ft), the most common plot size for a family home."),
    dict(slug="30x50-house-design", title="30x50 House Design", filt=dict(plot=(30, 50)),
         keywords="30x50 house design, 30x50 house plan, 30 by 50 house plan, 1500 sq ft house design",
         blurb="Plans for a 30 by 50 ft plot (1,500 sq ft) with room for extra bedrooms and a car porch."),
    dict(slug="north-facing-house-design", title="North Facing House Design", filt=dict(facing="N"),
         keywords="north facing house design, north facing house plan, north facing plan, north facing floor plan",
         blurb="Plans for plots where the entrance faces north, with rooms placed to suit the road side."),
    dict(slug="east-facing-house-design", title="East Facing House Design", filt=dict(facing="E"),
         keywords="east facing house design, east facing house plan, east facing floor plan, east facing home design",
         blurb="Plans for plots where the entrance faces east, so morning light reaches the main rooms."),
    dict(slug="south-facing-house-design", title="South Facing House Design", filt=dict(facing="S"),
         keywords="south facing house design, south facing house plan, south facing floor plan",
         blurb="Plans for plots where the entrance faces south, with layouts that manage sun and heat."),
    dict(slug="west-facing-house-design", title="West Facing House Design", filt=dict(facing="W"),
         keywords="west facing house design, west facing house plan, west facing floor plan",
         blurb="Plans for plots where the entrance faces west, with layouts that handle strong afternoon sun."),
]

BY_SLUG = {t["slug"]: t for t in TOPICS}


def predicate(topic):
    f = topic["filt"]
    styles = f.get("styles")
    floors = f.get("floors")
    beds = f.get("beds")
    plot = f.get("plot")
    facing = f.get("facing")

    def ok(d):
        if styles and d["style"] not in styles:
            return False
        if floors and d["floors"] != floors:
            return False
        if beds and d["beds"] != beds:
            return False
        if plot and (d["w"], d["d"]) != plot:
            return False
        if facing and d["facing"] != facing:
            return False
        return True
    return ok
