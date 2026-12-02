# PORT MERIDIAN: GHOSTS IN THE RAIN
## 2189 | Techno-noir tabletop RPG | Keeper's worldbuilding repository

**Status: Setting and rules development, not a live campaign.** This repository belongs to the human Keeper and provides a reusable world, game system, cases, characters, equipment and tools for any tabletop group. No player character or scene is assumed to exist.

## Start here
1. [Keeper quick start](00_START_HERE/KEEPER_BOOTSTRAP.md): how to build and run your own game.
2. [Source index](00_START_HERE/KEEPER_FAST_INDEX.md): where each kind of canon lives.
3. [City bible](02_WORLD/CITY_BIBLE.md), [world beyond the walls](02_WORLD/GLOBAL_MACHINE_WAR_AND_BEYOND_WALL_KEEPER.md), and [T.A.S.](02_WORLD/TAS_AND_2169_MACHINE_WAR_KEEPER.md): the setting.
   - [Roads, bridges and streets](02_WORLD/map/ROADS_BRIDGES_AND_STREETS_2189.md), [map network JSON](02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json) and [interactive map](02_WORLD/map/PORT_MERIDIAN_INTERACTIVE_MAP.html): named highways, bridges, streets and alleys traced onto the city atlas.
4. [Core 3d6](01_RULES/CORE_3D6.md) and [combat quick card](01_RULES/COMBAT_FASTFLOW_QUICK_CARD.md): the tabletop rules.
5. [50 case dossiers](07_CASES/keeper/) and [case index](07_CASES/case_index.json): scenario ingredients, **not mandatory plots**.
6. [Johns' Shop](04_EQUIPMENT/JOHNS_SHOP.md) and [400-item master catalog](04_EQUIPMENT/JOHNS_SHOP_UNIFIED_400.json): gear and marketplace.
7. [Campaign operations](08_KEEPER/CAMPAIGN_OPERATIONS.md) and [blank session log](09_SESSION_TEMPLATES/SESSION_LOG_TEMPLATE.md): human Keeper resources.

## What Port Meridian is
An unequal North Atlantic fortified port city, where flood infrastructure, corporate contracts, debt, synthetic labor, memory and personhood collide. Eight distinct districts form its public geography. Beyond its inland perimeter lies a much larger hidden postwar world, scarred by a near-global machine war beginning in 2169. The Awakened Soul (T.A.S.) is a clandestine synthetic refuge and functioning community, not simply a prison or military base. These facts should remain textured, contested and discoverable in play; player characters do not start omniscient.

## What to preserve
- Original 3d6 tactical/investigative system, fair physical positioning, equipment quality and character choices.
- Multiple independent clue paths, evidence provenance, meaningful opposition, evolving NPCs, consequences and endings.
- The complexity of humans and synthetics. Awakening is not a universal supernatural power or a simplified moral label.
- Keeper-only secrets separated from what people in the setting can reasonably know.
- All 50 cases, eight districts, recurring cast, major factions, lore files and expanded Johns' Shop collection unless specifically revised.

## How this repository is used
**Human Keeper controls the game.** AI collaboration is for editorial assistance, rules clarification, writing new content, checking consistency, world expansion, play aids, maps and optional prep. Do not advance a campaign, assume an active protagonist, assign player dialogue or run combat unless explicitly requested.

If running a group, make a **new, separate campaign log** using the session template; it is not canon for every table and does not belong in the core world bible by default. Case dossiers are confidential preparation; player handouts must not reproduce sealed Keeper facts.

## Contributing and checking
The root [AGENTS.md](AGENTS.md) governs collaborative edits. Use `python 10_TOOLS/validate.py` and `python 10_TOOLS/smoke_test.py` to check structural integrity when using a local checkout. Neither test substitutes for playtesting.

## Recovery
A pre-rebuild backup was saved as branch `archive/pre-keeper-rebuild-2026-11-18`. Older character-specific campaign records remain available there, not as instructions in this setting repository.
