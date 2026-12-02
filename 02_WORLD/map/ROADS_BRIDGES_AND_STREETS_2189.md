# Port Meridian: Roads, Bridges and Streets (2189)

> **Generated file.** Source of truth: `02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json`. Edit the JSON, then run `python3 10_TOOLS/map_tools.py build`.

**Status:** Keeper-authorized public atlas canon for the names of highways, bridges, streets, alleys, waterways and transit interchanges traced from the base city atlas image (`02_WORLD/map/PORT_MERIDIAN_CITY_ATLAS_V1.jpg`). It builds on `02_WORLD/MUNICIPAL_STREET_ATLAS_2189.md`: all 88 indexed addresses and the AS-M01 memorial keep their existing street names, and MR-25 Meridian Reach Bridge keeps its existing ID, length and table-dependent status. Geometry is schematic; a drawn line is not survey evidence, and no route is guaranteed safe, open or unwatched in play.

## How to read the data
- Coordinates are pixels on the base image (2048×1918), origin top-left, north up.
- Rough scale: **7.69 m per pixel** (derived so the district outlines total 142.8 km²). Use it for travel-time estimates only.
- IDs: `MR-01`–`MR-19` highways; `MR-20`–`MR-39` bridges; `T-#` transit interchanges; `ST-<district>-##` streets; `AL-<district>-##` alleys; `WW-##` waterways; `FL-##` ferry lanes; `TL-##` rail/tram lines; `MZ-*` margin zones outside the eight districts.
- Every route lists `connects_to` in the JSON, so an app can build a routing graph directly. Ruined spans and raised bascule leaves are marked with `gap`.
- **Base atlas colors:** yellow = highway, pale = secondary parkway, pink = Lantern Mile neon route.

## Highways
| ID | Name | Line | Runs | Districts | Length | Notes |
|---|---|---|---|---|---|---|
| `MR-01` | **Coilgate Expressway** | yellow | Registry Bridge, Saint Coil → Coilgate Interchange (T-1) | Saint Coil, Crownline | 2.6 km | Saint Coil's northern belt along the Ridgewater bank. Court vans, ambulance convoys and registry buses use it to reach Coilgate Interchange. |
| `MR-02` | **Crown Ridge Expressway** | yellow | Coilgate Interchange (T-1) → Ivory Ridge Road, upper Crownline | Crownline, Saint Coil | 2.8 km | Climbs from Coilgate Interchange onto Crownline's stabilized terraces and runs its north shore. Toll gantries read residency credentials; magnetic guideway lane for hover sedans. |
| `MR-03` | **Westway** | yellow | Coilgate Interchange (T-1) → Canal Mouth Interchange (T-3) | Crownline, Saint Coil, Lantern Mile, Ashborough | 4.2 km | North–south trunk on the seam between Saint Coil and Lantern Mile, linking Coilgate Interchange to Canal Mouth Interchange. The busiest commuter route on the west side. |
| `MR-04` | **Crown Concourse** | yellow | Westway at Crownline/Lantern Mile seam → Halo Stack north shore via Citadel Junction (T-2) | Crownline, Saint Coil, Lantern Mile, Halo Stack | 6.0 km | Elevated boundary road between Crownline and Lantern Mile. Crownline residents call the neon below it 'the view'; Lantern Mile workers call the Concourse 'the ceiling'. |
| `MR-05` | **Halo Beltway** | yellow | Loop around Halo Stack → Spindle West Gate (T-4) and Spindle South Gate (T-5) | Halo Stack, The Graft, Lantern Mile | 11.8 km | Ring expressway around Halo Stack. Upper decks carry corporate traffic; a lower service deck feeds the Undersink. Spindle West Gate and Spindle South Gate interchange with it. |
| `MR-06` | **Canal Expressway** | yellow | Canal Mouth Interchange (T-3) → Memorial Ring, northwest Ashborough | Saint Coil, Ashborough | 3.1 km | Runs west from Canal Mouth Interchange along Ashborough's northern edge and the Saint Coil Canal, joining the Memorial Ring. |
| `MR-07` | **Memorial Ring** | yellow | Loop around Ashborough → Canal Mouth Interchange (T-3) | Ashborough, Breakwater, Saint Coil | 13.5 km | Ashborough's loop highway, circling the terraces and passing the Meridian Memorial Grounds. Funeral processions have right of way on the inner lane by long custom, not by law. |
| `MR-08` | **Foundry Freeway** | yellow | Spindle South Gate (T-5) → Saltstep Junction (T-6) | Halo Stack, The Graft, Tidehook | 5.0 km | Heavy-freight route down The Graft's eastern edge from Spindle South Gate to Saltstep Junction. Fabrication trucks, ore haulers and night shift buses. |
| `MR-09` | **Tidehook Freight Expressway** | yellow | Saltstep Junction (T-6) → Gantry Mouth Bascule, west Tidehook | Tidehook | 8.6 km | Container trunk through Tidehook from Saltstep Junction to the western quays and the Gantry Mouth Bascule. Customs scanners sit at both ends. |
| `MR-10` | **Furnace Cut** | yellow | Smelter Street, central Graft → Tidehook Freight Expressway | The Graft, Tidehook | 3.7 km | Sunken expressway cut through The Graft's factory blocks down to the Tidehook Freight Expressway. Railmouth Underpass sits beneath its northern ramps. |
| `MR-11` | **Ridgeline Parkway** | pale | Westwater Bridge → North Ridge Settlements, east end | Crownline | 7.1 km | Two-lane parkway along the North Ridge Settlements bank of the Ridgewater. Not a yellow expressway on the base atlas; included because every north bridge lands on it. |
| `MR-12` | **Lantern Causeway** | pink | Meridian Reach Bridge Lantern Mile ramp → Foundry Freeway, east Graft | Lantern Mile, The Graft | 9.6 km | Pink-lit boulevard on the base atlas. Leaves Lantern Mile's south tip, crosses Velvet Crossing and runs the western and southern edge of The Graft beside the Graft Reach to the Foundry Freeway. |

## Bridges
| ID | Name | Type | Status | Connects | Crosses | Notes |
|---|---|---|---|---|---|---|
| `MR-20` | **Westwater Bridge** | road | open | North Ridge Settlements ↔ Saint Coil | Westwater | Low girder bridge from the Ridgeline Parkway into Saint Coil's west quarter. |
| `MR-21` | **Registry Bridge** | road | open | North Ridge Settlements ↔ Saint Coil | Ridgewater | Settlement families cross it to queue at the Registry of Licensed Persons; the queue often starts on the bridge itself. |
| `MR-22` | **Coilgate Bridge** | road | open | North Ridge Settlements ↔ Saint Coil | Ridgewater | Short span from the Ridgeline Parkway to the Coilgate Interchange approaches. |
| `MR-23` | **Crownwater Bridge** | road | open | North Ridge Settlements ↔ Crownline | Ridgewater | Gated Crownline span. Residency scanners on the south end; ridge workers need a day pass. |
| `MR-24` | **Heron Bridge** | road | open | North Ridge Settlements ↔ Crownline | Ridgewater | Narrow service bridge used by gardeners, cleaners and delivery crews entering Crownline. |
| `MR-25` | **Meridian Reach Bridge** | road and utility | continuity dependent | Saint Coil ↔ Halo Stack | Meridian Cut | Existing canon: 2.5-mile road and utility bridge from Saint Coil's east approach to Halo Stack's lower service approach over the Meridian Cut. This atlas adds a ramp down to the Lantern Mile shore near the Lantern Causeway. Destroyed in one tabletop group's continuity; intact on the base atlas. Set its status per table. The drawn line runs longer than 4.02 km at the derived map scale; the canon length governs. |
| `MR-26` | **Old Meridian Bridge** | road | ruined | Ashborough ↔ The Graft | Meridian Harbor | Labelled ruined on the base atlas. The middle spans are gone; both stubs still stand and are walkable to their broken ends. When and how it fell is not fixed by this atlas. |
| `MR-27` | **Fieldgate Bridge** | road | open | Westfield Terraces ↔ Saint Coil | Westwater | Farm traffic and produce trucks into Saint Coil's west quarter. |
| `MR-28` | **Lychgate Bridge** | road | open | Saint Coil ↔ Ashborough | Saint Coil Canal | Carries hearses and families from Saint Coil's mortuaries toward Ashborough's cemeteries. |
| `MR-29` | **The Blue Stair** | footbridge | open | Saint Coil ↔ Ashborough | Saint Coil Canal | Existing location SC-10: lit public footbridge over a deep channel linking court, hospital and transit. |
| `MR-30` | **Velvet Crossing** | road | open | Lantern Mile ↔ The Graft | Meridian Cut | Carries the Lantern Causeway from Lantern Mile's south tip into The Graft. Pink-lit; busy at shift change and closing time. |
| `MR-31` | **Patchwork Bridge** | road | open | The Graft ↔ Tidehook | Graft Reach | Patched so often its deck plates do not match. Graft residents walk it to dock shifts. |
| `MR-32` | **Shiftchange Bridge** | road | open | The Graft ↔ Tidehook | Graft Reach | Pedestrian-heavy span packed twice a day when Tidehook shifts turn over. |
| `MR-33` | **Furnace Cut Bridge** | expressway | open | The Graft ↔ Tidehook | Graft Reach | Carries the Furnace Cut expressway over the Graft Reach. |
| `MR-34` | **Gantry Mouth Bascule** | bascule | movable | Ashborough ↔ Tidehook | Gantry Mouth | Twin-leaf lift bridge across the harbor entrance, drawn on the base atlas with its leaves raised. Closed to road traffic whenever ships pass; the lift schedule is a usable pressure in chases. |
| `MR-35` | **Breakstone Bridge** | road | open | Ashborough ↔ Breakwater | Meridian Harbor | Links Ashborough's southern terraces to the western seawall and South Barrier Road. |
| `MR-36` | **Eastbank Bridge** | road | open | The Graft ↔ East Bank | East Sound | Single-lane bridge from the Foundry Freeway to the East Bank. |

## Transit interchanges (the T icons)
| ID | Name | Serves | Routes meeting here |
|---|---|---|---|
| `T-1` | **Coilgate Interchange** | Saint Coil, Crownline, Lantern Mile | Coilgate Expressway, Crown Ridge Expressway, Westway |
| `T-2` | **Citadel Junction** | Crownline, Lantern Mile, Halo Stack | Crown Concourse, Rosen Ascent, Citadel Link |
| `T-3` | **Canal Mouth Interchange** | Saint Coil, Ashborough | Westway, Canal Expressway, Memorial Ring, Meridian Reach Bridge |
| `T-4` | **Spindle West Gate** | Lantern Mile, Halo Stack, The Graft | Halo Beltway, Gate Street |
| `T-5` | **Spindle South Gate** | Halo Stack, The Graft | Halo Beltway, Foundry Freeway |
| `T-6` | **Saltstep Junction** | Tidehook, The Graft, Breakwater | Foundry Freeway, Tidehook Freight Expressway |

## Rail, tram and ferry
- `TL-01` **The Saffron Line** — Existing LM-07 entertainment tram, drawn as a loop through Lantern Mile. Platform 7 is the named site.
- `TL-02` **Spindle Transit Ring** — Existing HS-08 corporate magnetic rail interchange, drawn as the inner ring around Halo Stack Campus (street address: 8 Spindle Loop).
- `FL-01` **Eastgate Ferry Lane** — Ferry and launch lane to the Eastgate Islands; no fixed bridge appears on the base atlas.
- `FL-02` **Blue Mercy Ferry Lane** — Route of the existing Blue Mercy Ferry (TI-06) across Meridian Harbor.

## Waterways
- `WW-01` **Meridian Harbor** (harbor) — The inner harbor between Ashborough, The Graft and Tidehook; open to the Atlantic through the Gantry Mouth.
- `WW-02` **Saint Coil Canal** (canal) — Separates Saint Coil from Ashborough; crossed by Lychgate Bridge and The Blue Stair.
- `WW-03` **Meridian Cut** (estuarial channel) — Existing canon waterway crossed by MR-25 Meridian Reach Bridge; this atlas places it along the inner harbor's north arm, below Lantern Mile.
- `WW-04` **Graft Reach** (channel) — Working channel between The Graft and Tidehook; four bridges cross it.
- `WW-05` **Ridgewater** (river) — River between the North Ridge Settlements and Saint Coil/Crownline.
- `WW-06` **Westwater** (river) — Channel dividing Saint Coil from Westfield Terraces and Ashborough's northwest edge.
- `WW-07` **East Sound** (sound) — Named after the existing East Sound Desal (BW-10). Water east of Halo Stack and The Graft.
- `WW-08` **Gantry Mouth** (harbor entrance) — The harbor entrance spanned by the Gantry Mouth Bascule.

## Landmarks labelled on the base atlas
- `LMK-01` **Citadel Tower** — Tallest tower on the base atlas. Owner, occupants and purpose are not fixed by this atlas.
- `LMK-02` **Meridian General Hospital** — Labelled on the base atlas. Its relationship to SC-03 Harrow Trauma Center (next door) is a Keeper decision.
- `LMK-03` **Meridian Memorial Grounds** — Memorial park. This atlas places AS-M01 Ashborough Square Machine War Memorial inside it.
- `LMK-04` **Halo Stack Campus** — Central research precinct inside the Spindle Transit Ring. HS-01 is placed here; other tenants undecided.
- `LMK-05` **Old Meridian Bridge (ruined)** — See MR-26

## Margin zones outside the eight districts
- `MZ-NR` **North Ridge Settlements** — Shown on the base atlas outside the eight districts. Whether these settlements sit inside or beyond the landward perimeter wall is NOT fixed by this atlas — Keeper decision.
- `MZ-WF` **Westfield Terraces** — Farm plots west of Saint Coil, reached by Fieldgate Bridge. Name is new atlas canon; perimeter status is a Keeper decision.
- `MZ-EI` **Eastgate Islands** — Offshore islets northeast of Halo Stack. No fixed bridge is drawn; reached by the Eastgate Ferry Lane. Ownership and population undecided.
- `MZ-EB` **East Bank** — Wooded bank east of The Graft, reached by Eastbank Bridge. Perimeter status is a Keeper decision.

## Streets and alleys by district
Streets marked ★ are new names from this atlas; the rest come from existing municipal addresses. *Arterial* means a through-route that other streets feed.

### Crownline · CR
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-CR-01` | Caldwell Esplanade | boulevard, arterial | `CR-01` Caldwell Hall (101) |  |
| `ST-CR-02` | Pearl Row | row | `CR-02` Mother-of-Pearl House (18) |  |
| `ST-CR-03` | Canopy Rise | way | `CR-03` Crownline Botanical Roofs (81) |  |
| `ST-CR-04` | Ivory Terrace | terrace | `CR-04` White Meridian Clinic (6) |  |
| `ST-CR-05` | Rosen Ascent | way, arterial | `CR-05` Rosen Lift (200) |  |
| `ST-CR-06` | Peregrine Way | way | `CR-06` Peregrine Club (9) |  |
| `ST-CR-07` | Glasswater Promenade | promenade, arterial | `CR-07` Glasswater Apartments (700) |  |
| `ST-CR-08` | Writ Plaza | plaza | `CR-08` Writ House (14) |  |
| `ST-CR-09` | Tenth Bell Crescent | crescent | `CR-09` Tenth Bell School (10) |  |
| `ST-CR-10` | Null Ridge Drive | road | `CR-10` Ridge Null Park (250) |  |
| `ST-CR-11` | Pale Service Road | road | `CR-11` The Pale Garage (11) |  |
| `ST-CR-12` | Ivory Ridge Road ★ | road, arterial | — | Upper Crownline crest road from the end of the Crown Ridge Expressway to the Citadel side. |
| `ST-CR-13` | Citadel Link ★ | road | — | Ramp road joining Citadel Junction to the Halo Beltway. |
| `ST-CR-14` | Coilgate Approach ★ | road | — | Short approach from Coilgate Bridge onto the Crown Ridge Expressway. |
| `ST-CR-15` | Vantage Steps ★ | stairs | — | Public stair-street descending from Caldwell Esplanade to the Crown Concourse; the only free pedestrian route down. |

**Alleys:** `AL-CR-01` **Valet's Cut** ★ — Service alley behind the esplanade towers; car-return bays and staff smoking doors. · `AL-CR-02` **Gilt Mews** ★ — Gated mews; delivery drones land on the roof hatches.

### Saint Coil · SC
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-SC-01` | Judicature Square | plaza | `SC-01` Coil Courthouse (1) |  |
| `ST-SC-02` | Archive Close | close | `SC-02` Evidence Basilica (20) |  |
| `ST-SC-03` | Mercy Avenue | avenue, arterial | `SC-03` Harrow Trauma Center (88) |  |
| `ST-SC-04` | Persons Registry Walk | walk | `SC-04` Registry of Licensed Persons (4) |  |
| `ST-SC-05` | Constabulary Steps | stairs | `SC-05` Thirteen-Step Station (13) |  |
| `ST-SC-06` | Quoin Ledger Boulevard | boulevard, arterial | `SC-06` Quoin Tower (160) |  |
| `ST-SC-07` | Petition Arcade | passage | `SC-07` Legal Aid Atrium (32) |  |
| `ST-SC-08` | Bell of Mercy Lane | lane | `SC-08` Saint Coil Chapel (8) |  |
| `ST-SC-09` | Examiner's Row | row | `SC-09` Civic Mortuary East (19) |  |
| `ST-SC-10` | Channel Crossing | street | `SC-10` The Blue Stair (10) |  |
| `ST-SC-11` | Public Accounts Plaza | plaza | `SC-11` Audit Hall (22) |  |
| `ST-SC-12` | Charter Street ★ | street, arterial | — | Old civic spine running south from the Coilgate Expressway into the court quarter. |
| `ST-SC-13` | Canalside ★ | road, arterial | — | Service road along the north bank of the Saint Coil Canal. |
| `ST-SC-14` | Westwater Road ★ | road, arterial | — | West-quarter road from Westwater Bridge down to Fieldgate Bridge. |

**Alleys:** `AL-SC-01` **Clerk's Ginnel** ★ — Narrow paper-runner shortcut between Archive Close and Quoin Ledger Boulevard. · `AL-SC-02` **Stretcher Alley** ★ — Ambulance-width alley between Harrow Trauma Center and Meridian General.

### Lantern Mile · LM
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-LM-01` | Lowlight Parade | promenade | `LM-01` Lowlight Opera (1) |  |
| `ST-LM-02` | Honeycomb Passage | passage | `LM-02` Honeycomb Arcade (62) |  |
| `ST-LM-03` | Mirror Row | row | `LM-03` Third Mirror Studios (3) |  |
| `ST-LM-04` | Ravel Street | street, arterial | `LM-04` Ravel Street (Blocks 100–180) |  |
| `ST-LM-05` | Eidolon Terrace | terrace | `LM-05` Eidolon Rooms (27) |  |
| `ST-LM-06` | Candlebox Lane | lane | `LM-06` Candlebox Cinema (6) |  |
| `ST-LM-07` | Signal Row | row | `LM-08` Velvet Wire Station (19) |  |
| `ST-LM-08` | Orchid Walk | walk | `LM-09` Blue Orchid Pharmacy (44) |  |
| `ST-LM-09` | Sleepless Square | plaza | `LM-10` Sleepless Square (Central Plaza) |  |
| `ST-LM-10` | Marionette Close | close | `LM-11` The Marionette Vault (11) |  |
| `ST-LM-11` | Gate Street ★ | street | — | Lantern Mile's east exit to Spindle West Gate. |
| `ST-LM-12` | Neon Row ★ | street, arterial | — | Upper Lantern Mile club strip under the Crown Concourse. |
| `ST-LM-13` | Afterglow Way ★ | way | — | Late-night spur from Ravel Street down to the Meridian Reach Bridge landing. |

**Alleys:** `AL-LM-01` **Velvet Gutter** ★ — Wet back alley behind the Ravel Street kitchens. · `AL-LM-02` **Hushmoney Alley** ★ — Unlit alley behind the Lowlight Opera stage door. · `AL-LM-03` **Afterhours Passage** ★ — Covered passage between Signal Row and Eidolon Terrace.

### Halo Stack · HS
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-HS-01` | Aster Campus Way | way | `HS-01` Aster Vale Cognition Campus (1) |  |
| `ST-HS-02` | Trellis Spire | way | `HS-02` Trellis Tower (200) |  |
| `ST-HS-03` | Northlight Matrix Avenue | avenue, arterial | `HS-03` Northlight Control Atrium (30) |  |
| `ST-HS-04` | Condenser Row | row | `HS-04` The Undersink (Lower Deck 4) |  |
| `ST-HS-05` | Parallax Optics Drive | road | `HS-05` Parallax Labs (5) |  |
| `ST-HS-06` | Skybridge Promenade | promenade | `HS-06` Skybridge 44 (44) |  |
| `ST-HS-07` | Orison Data Terrace | terrace | `HS-07` Orison Server Farm (70) |  |
| `ST-HS-08` | Spindle Loop | loop | `HS-08` Spindle Transit Ring (8) |  |
| `ST-HS-09` | Glasswell Crescent | crescent | `HS-09` Glasswell Residency (19) |  |
| `ST-HS-10` | Morrow Assembly Road | road | `HS-10` Morrow Fabrication Vault (10) |  |
| `ST-HS-11` | Helix Assessment Court | court | `HS-11` Helix Arbitration Lab (11) |  |
| `ST-HS-12` | Undersink Ramp ★ | road | — | Service ramp off the Halo Beltway's lower deck into the Undersink. |
| `ST-HS-13` | Northshore Drive ★ | road, arterial | — | Coast road along Halo Stack's north edge toward the Eastgate Ferry Lane. |
| `ST-HS-14` | Campus Radial East ★ | road | — | Radial road from the Spindle Transit Ring to the Beltway's east side. |

**Alleys:** `AL-HS-01` **Coolant Drip Alley** ★ — Undersink alley under the Beltway's lower deck; condensate rains all day. · `AL-HS-02` **Badge-Out Walk** ★ — Glass-roofed staff walkway; every door logs a badge.

### The Graft · GR
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-GR-01` | Patchwork Lane | lane | `GR-01` Patchwork Exchange (10) |  |
| `ST-GR-02` | Ada Service Row | row | `GR-02` Saint Ada Clinic (77) |  |
| `ST-GR-03` | Hearth Commons | plaza | `GR-03` Twenty-Two Kitchens (22) |  |
| `ST-GR-04` | Red Lift Yard | yard | `GR-04` The Red Lift (4) |  |
| `ST-GR-05` | Brass Orchard Roofway | skywalk | `GR-05` Brass Orchard (15) |  |
| `ST-GR-06` | Hinge Lane | lane | `GR-06` Hinge Nine (9) |  |
| `ST-GR-07` | Marlow Furnace Road | road, arterial | `GR-07` Marlow Foundry (71) |  |
| `ST-GR-08` | Railmouth Cut | underpass | `GR-08` Railmouth Underpass (Arch 8) |  |
| `ST-GR-09` | Remembrance Walk | walk | `GR-09` The Whisper Bench (90) |  |
| `ST-GR-10` | Northpaw Street | street | `GR-10` Northpaw Shelter (12) |  |
| `ST-GR-11` | Screwturn Court | court | `GR-11` Sixth Screw Guild (6) |  |
| `ST-GR-12` | Smelter Street ★ | street, arterial | — | Cross-Graft street linking the Lantern Causeway, Furnace Cut and Foundry Freeway. |
| `ST-GR-13` | Sootfall Street ★ | street, arterial | — | North–south workshop street from Smelter Street to the Lantern Causeway. |

**Alleys:** `AL-GR-01` **Solder Alley** ★ — Workshop alley of repair benches and stripped actuators. · `AL-GR-02` **Sparkfall Ginnel** ★ — Narrow lane under foundry conveyors; hot slag sparks drop from overhead. · `AL-GR-03` **Kettle Row** ★ — Back alley of the Twenty-Two Kitchens supply doors.

### Tidehook · TI
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-TI-01` | Bulkhead Quay | quay, arterial | `TI-01` Harbor Nine (9) |  |
| `ST-TI-02` | Gantry Row | row | `TI-02` The Green Crane (6) |  |
| `ST-TI-03` | Hookmarket Quay | quay, arterial | `TI-03` Hookmarket (31) |  |
| `ST-TI-04` | Mercy Float | pier | `TI-04` Barge Saint Elmo (Berth 4) |  |
| `ST-TI-05` | Shift Ledger Lane | lane | `TI-05` K-Line Dispatch (55) |  |
| `ST-TI-06` | Bluewater Steps | stairs | `TI-06` Blue Mercy Ferry (Pier 6) |  |
| `ST-TI-07` | Copper Basin Road | road | `TI-07` Rig Three Drydock (3) |  |
| `ST-TI-08` | Cask Inspection Drive | road | `TI-08` Cask Customs (80) |  |
| `ST-TI-09` | Longshore Commons | plaza | `TI-09` Longshore Kitchen (12) |  |
| `ST-TI-10` | Saltstep Utility Road | road | `TI-10` Saltstep Substation (27) |  |
| `ST-TI-11` | Bell Buoy Lane | lane | `TI-11` Hollow Sound Buoyyard (44) |  |
| `ST-TI-12` | Patchwork Landing ★ | road | — | Tidehook landing road from Patchwork Bridge down to Longshore Commons. |
| `ST-TI-13` | Turnover Lane ★ | lane | — | Lane from Shiftchange Bridge to First Spine Road; packed at shift change. |
| `ST-TI-14` | First Spine Road ★ | road, arterial | — | Named for the 2113–2124 First Spine harbor works. This atlas does not fix the original First Spine alignment. |
| `ST-TI-15` | Craneway ★ | road | — | Short connector from the Freight Expressway down to Bulkhead Quay. |
| `ST-TI-16` | Saltstep Road ★ | road | — | Utility road from the Freight Expressway past Saltstep Substation. |

**Alleys:** `AL-TI-01` **Rope Walk** ★ — Long covered alley once used to lay rope, now stacked with net lockers. · `AL-TI-02` **Gutting Alley** ★ — Fish-cleaning alley behind Hookmarket; slick at all hours. · `AL-TI-03` **Bilge Lane** ★ — Container-lined lane between the Freight Expressway and the berths.

### Ashborough · AS
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-AS-01` | Hush Garden Walk | walk | `AS-01` Hush Garden (1) |  |
| `ST-AS-02` | Cinderworks Road | road | `AS-02` The Emberworks (22) |  |
| `ST-AS-03` | Vigil Lantern Way | way | `AS-03` Vigil House (3) |  |
| `ST-AS-04` | Choir Loft Alley | alley | `AS-05` Second-Hand Choir Loft (5) |  |
| `ST-AS-05` | Cinder Market Road | road, arterial | `AS-06` The Cinder Market (66) |  |
| `ST-AS-06` | Rook's Rest Crescent | crescent | `AS-07` Rook's Rest (7) |  |
| `ST-AS-07` | Ashline Viaduct | viaduct | `AS-08` Ashline Viaduct (Ramp 8) |  |
| `ST-AS-08` | Blackbell Grave Road | road | `AS-09` Blackbell Cemetery (9) |  |
| `ST-AS-09` | Briar Terrace | terrace | `AS-10` Briar Tenements (10) |  |
| `ST-AS-10` | Archive Courtyard | yard | `AS-11` Archive Nine (9) |  |
| `ST-AS-11` | Ashborough Square | plaza | `AS-M01` Ashborough Square Machine War Memorial (1) |  |
| `ST-AS-12` | Terrace Climb ★ | street, arterial | — | Main street through the upper terraces past the Memorial Grounds. |
| `ST-AS-13` | Lantern-Hill Road ★ | road, arterial | — | Old north–south road through Ashborough's residential slopes. |

**Alleys:** `AL-AS-01` **Ashfall Alley** ★ — Stepped alley of reclaimed brick and soot-stained murals. · `AL-AS-02` **Candle Ginnel** ★ — Passage where mourners buy candles on the way to Blackbell Cemetery.

### Breakwater · BW
| ID | Street | Kind | Addresses on it | Notes |
|---|---|---|---|---|
| `ST-BW-01` | South Barrier Road | road, arterial | `BW-01` South Gate Twelve (12) |  |
| `ST-BW-02` | Beacon Reach | street | `BW-02` Beacon Array (2) |  |
| `ST-BW-03` | Salt House Lane | lane | `BW-03` Salt House Co-op (3) |  |
| `ST-BW-04` | Outer Teeth Breakline | street | `BW-04` The Outer Teeth (Marker 4) |  |
| `ST-BW-05` | Mender Quay | quay | `BW-05` Mender Dock (5) |  |
| `ST-BW-06` | Tidal Turbine Way | way | `BW-06` Northlight Turbine Nine (9) |  |
| `ST-BW-07` | Weatherhold Crescent | crescent | `BW-07` The Weatherhold (77) |  |
| `ST-BW-08` | Drift Chapel Walk | walk | `BW-08` Drift Chapel (8) |  |
| `ST-BW-09` | Fallow Control Road | road | `BW-09` Fallow Control Road (Gate 9) |  |
| `ST-BW-10` | East Sound Utility Lane | lane | `BW-10` East Sound Desal (10) |  |
| `ST-BW-11` | Seaward Steps | stairs | `BW-11` Seaward Funeral Fleet (Pier 11) |  |
| `ST-BW-12` | Gatekeeper Road ★ | road | — | Access from South Barrier Road out to South Gate Twelve. |
| `ST-BW-13` | Turbine Spur ★ | road | — | Service spur to the tidal turbine bays. |

**Alleys:** `AL-BW-01` **Spray Alley** ★ — Alley inside the seawall works; wave spray comes over the parapet. · `AL-BW-02` **Sandbag Row** ★ — Short lane of stacked flood barriers between the Weatherhold and South Barrier Road.

**Sites addressed by facility rather than street:** `LM-07` The Saffron Line (Saffron Line); `AS-04` Old Beryl Station (Old Beryl Station).

## Left open for the Keeper
- Whether North Ridge Settlements, Westfield Terraces, Eastgate Islands and East Bank lie inside or beyond the landward perimeter wall.
- Status of MR-25 Meridian Reach Bridge at each table (intact on the base atlas; destroyed in one tabletop continuity).
- When and how the Old Meridian Bridge was ruined.
- Citadel Tower's owner and occupants.
- Whether Harrow Trauma Center (SC-03) is part of Meridian General Hospital.
