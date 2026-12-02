# Port Meridian Map — Guide for an AI Assistant

**Read this file first.** It explains the files in this package, what each field means, and the rules for using the data. The package describes the road, bridge, street and alley network of Port Meridian, an original 2189 techno-noir tabletop RPG city, traced onto the official city atlas image.

## Files in this package

| File | What it is | How to use it |
|---|---|---|
| `AI_INTEGRATION_GUIDE.md` | This guide | Read first |
| `PORT_MERIDIAN_MAP_NETWORK_2189.json` | **Source of truth.** Every district, highway, bridge, street, alley, waterway, station, landmark and indexed site, with IDs, descriptions, pixel geometry and connections | Parse this for any map, routing or lookup work |
| `ROADS_BRIDGES_AND_STREETS_2189.md` | The same data as readable tables, generated from the JSON | Use for quick name lookups and to quote descriptions |
| `PORT_MERIDIAN_CITY_ATLAS_V1.jpg` | The base atlas image, 2048×1918 px | All coordinates in the JSON are pixels on this image |
| `PORT_MERIDIAN_INTERACTIVE_MAP.html` | A working reference viewer with the JSON embedded | Open it in a browser next to the .jpg to see the intended result |

If the JSON and the Markdown ever disagree, **the JSON wins**.

## Coordinates and scale

- Every `point` is `[x, y]` and every `polyline`/`polygon`/`centerline` is a list of `[x, y]` points, in **pixels on `PORT_MERIDIAN_CITY_ATLAS_V1.jpg`**.
- Origin is the **top-left** corner; x increases east, y increases **south**. North is up.
- Image size: **2048 × 1918**. To overlay on the image at any display size, scale x by `displayWidth / 2048` and y by `displayHeight / 1918`. An SVG with `viewBox="0 0 2048 1918"` over the image needs no conversion at all.
- Rough scale: `meta.scale_m_per_px` ≈ **7.69 m per pixel**. `length_m_est` on each route uses this. It is for travel-time estimates only. The map is schematic, not a survey.
- One exception: **MR-25 Meridian Reach Bridge** is canonically **4,020 m** (`length_m_canon`). Its drawn line measures longer. Always use the canon length.

## ID scheme

| Prefix | Meaning | Example |
|---|---|---|
| `CR SC LM HS GR TI AS BW` | The eight districts | `TI` = Tidehook |
| `MR-01`–`MR-19` | Highways, expressways, parkways | `MR-05` Halo Beltway |
| `MR-20`–`MR-39` | Bridges | `MR-26` Old Meridian Bridge |
| `T-1`–`T-6` | Transit interchanges (the "T" icons on the image) | `T-3` Canal Mouth Interchange |
| `ST-<district>-##` | Streets | `ST-SC-03` Mercy Avenue |
| `AL-<district>-##` | Alleys | `AL-TI-01` Rope Walk |
| `WW-##` | Waterways | `WW-03` Meridian Cut |
| `FL-##` / `TL-##` | Ferry lanes / rail and tram lines | `TL-01` The Saffron Line |
| `MZ-*` | Margin zones outside the eight districts | `MZ-NR` North Ridge Settlements |
| `LMK-##` | Landmarks labelled on the image | `LMK-01` Citadel Tower |
| `XX-##` (e.g. `CR-01`) | The 88 indexed sites from the core sourcebook, plus `AS-M01` | `GR-07` Marlow Foundry |

District codes: **CR** Crownline · **SC** Saint Coil · **LM** Lantern Mile · **HS** Halo Stack · **GR** The Graft · **TI** Tidehook · **AS** Ashborough · **BW** Breakwater.

## JSON structure (top-level keys)

- **`meta`**: title, `base_image`, `image_size`, coordinate convention, `scale_m_per_px`, the `id_scheme`, `line_styles`, and `keeper_open` (questions the human Keeper has not decided; **do not answer them yourself**).
- **`districts`** (8): `id`, `name`, `tagline`, `polygon` (outline), `label_point`.
- **`margin_zones`** (4): areas outside the districts. Each has a `note` saying what is undecided about it.
- **`waterways`** (8): `centerline` (rivers, canals, channels) or `polygon` (the harbor), plus `kind` and `note`.
- **`transit_stations`** (6): `point`, the `districts` they serve, and the `routes` (IDs) that meet there.
- **`highways`** (12): `name`, `class`, `map_line` (`yellow` = drawn yellow on the image, `pale` = pale parkway, `pink` = Lantern Mile neon route), `from`/`to` text, `polyline`, `closed` (true for ring roads), `districts`, `length_m_est`, `description`, `connects_to`.
- **`bridges`** (17): `type` (road, footbridge, bascule, expressway, road_and_utility), **`status`**, `connects` (the two zones it joins), `crosses` (waterway ID), `polyline`, and optionally `gap`, `carries`, `location_id`.
- **`ferry_lanes`** / **`transit_lines`**: `polyline` routes, with `location_id` where they correspond to an indexed site.
- **`streets`** (111): `district`, `kind` (avenue, lane, quay, row, plaza…), `polyline`, `addresses` (IDs of indexed sites on it), `arterial` (true = through-route), `new_name` (true = named by this atlas; otherwise the name comes from an existing canon address), `description` (where written).
- **`alleys`** (19): same shape as streets; all are new names.
- **`landmarks`** (5): `point`, `district`, `note`.
- **`locations`** (89): the 88 indexed sites plus the `AS-M01` memorial. Fields: `name`, `district`, full `address`, `number_or_unit`, `street_id`, `point`, `public_role`.

## How the network connects

- Every route (highway, bridge, street, alley, ferry, transit line) has **`connects_to`**: the IDs of routes and stations it physically joins. Treat this as an adjacency list to build a routing graph. Edge weight = `length_m_est`.
- A route crossing over another without a junction is **not** listed as connected.
- Every street has been joined to the network, so any site can reach any other by road unless a bridge is closed (see below).
- Each location's `street_id` points to the street it is addressed on; that street's `addresses` lists it back.

## Bridge status: read before routing

| `status` | Meaning | Routing rule |
|---|---|---|
| `open` | Normal | Passable |
| `ruined` | **MR-26 Old Meridian Bridge.** The span inside `gap` is missing | Each end is walkable only up to the gap. **Never route across it.** |
| `movable` | **MR-34 Gantry Mouth Bascule.** A lift bridge, drawn with its leaves raised (`gap`) | Passable only when lowered. Treat as closed while ships pass. |
| `continuity_dependent` | **MR-25 Meridian Reach Bridge.** Intact on the base image, but **destroyed in one tabletop group's continuity** | **Ask the human Keeper which applies to their table** before routing across it. Never assume. |

## Canon rules (important)

This data belongs to a human Keeper's setting. Follow these rules when you use or extend it:

1. **Names, IDs and descriptions here are canon.** Do not rename, renumber or merge them. Add new items with new IDs following the scheme.
2. **Geometry is schematic.** A line shows roughly where a route runs. It is not proof that a route is safe, open, unwatched or unchanged in play.
3. **Do not decide anything in `meta.keeper_open`.** These are left open on purpose:
   - whether North Ridge, Westfield Terraces, Eastgate Islands and East Bank are inside or outside the landward perimeter wall
   - MR-25's status at a given table
   - when and how the Old Meridian Bridge was ruined
   - who owns Citadel Tower
   - whether Harrow Trauma Center (SC-03) is part of Meridian General Hospital
4. **Existing addresses come from the core sourcebook.** The 88 sites keep their street names exactly. `new_name: true` marks names this atlas invented.
5. **Public atlas only.** This package holds no Keeper-only secrets, case solutions or hidden locations. Do not infer secret routes or sanctuaries from it.
6. **No simulated play.** Building or querying the map does not advance in-game time or create events.

## Building an interactive map: a minimal recipe

1. Show `PORT_MERIDIAN_CITY_ATLAS_V1.jpg` as the background.
2. Put an SVG on top with `viewBox="0 0 2048 1918"` so JSON pixels map directly.
3. Draw layers in this order: districts (polygons) → waterways → streets/alleys → transit/ferry → highways → bridges → stations → landmarks → locations.
4. Suggested colors: highways in their `map_line` color (yellow `#ffc928`, pale `#e9e2b4`, pink `#ff4fc8`); streets `#5ef0b0` (thicker if `arterial`); alleys `#b28cff`; bridges white, ruined red, movable orange, continuity-dependent light red; draw each `gap` as a break.
5. On click, show `name`, `id`, `description`, `address` and `connects_to` (as links to the connected items).
6. For search, index `id`, `name`, `address`, `public_role` and `description`.

`PORT_MERIDIAN_INTERACTIVE_MAP.html` already does all of this and can be used as a reference implementation.

## Quick facts

- 8 districts · 12 highways · 17 bridges · 6 transit interchanges · 111 streets · 19 alleys · 8 waterways · 89 placed sites.
- The yellow highway lines on the image are MR-01 to MR-10. MR-11 Ridgeline Parkway is the pale road. MR-12 Lantern Causeway is the pink route.
- Ring roads: **MR-05 Halo Beltway** (Halo Stack) and **MR-07 Memorial Ring** (Ashborough).
- Busiest interchange: **T-3 Canal Mouth Interchange**, where the Westway, Canal Expressway, Memorial Ring and Meridian Reach Bridge meet.
