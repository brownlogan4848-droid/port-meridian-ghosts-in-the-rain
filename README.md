# PORT MERIDIAN: GHOSTS IN THE RAIN
### A complete noir investigation / tactical 3d6 tabletop roleplaying game

**Status:** Core campaign reference, version **2.0**. **Setting:** Port Meridian, North Atlantic reclamation zone, **2189**. **Primary role:** One independent human-presenting private detective licensed to retrieve synthetic workers deemed *deviant*, with room for additional equally autonomous player characters. **Genre:** rain-soaked techno-noir, institutional horror, corporate feudalism, class conflict, black-market medicine, debt, intimate synthetic personhood, practical brutal combat.

> Someone paid you to find a missing machine. You know how to do that. What nobody taught you was how to tell the difference between recovering property and kidnapping a person.

This is an **original world and ruleset**, inspired by the moral tensions, restrained high technology, power structures, atmosphere and investigative play of cyberpunk fiction. Port Meridian is **not** the city or continuity of any licensed videogame or film. Neither supernatural powers nor teleportation exist.

## Read in this order (Keeper)

1. [`00_START_HERE/KEEPER_FAST_INDEX.md`](00_START_HERE/KEEPER_FAST_INDEX.md) — shortest lookup path, then [`KEEPER_BOOTSTRAP.md`](00_START_HERE/KEEPER_BOOTSTRAP.md) for session protocol.
2. [`01_RULES/CORE_3D6.md`](01_RULES/CORE_3D6.md), [`01_RULES/COMBAT.md`](01_RULES/COMBAT.md), [`TACTICAL_EDGE_CASES.md`](01_RULES/TACTICAL_EDGE_CASES.md), [`01_RULES/INVESTIGATION.md`](01_RULES/INVESTIGATION.md).
3. [`03_PLAYER/CHARACTER_CREATION.md`](03_PLAYER/CHARACTER_CREATION.md), [`04_EQUIPMENT/WEAPONS_AND_MODS.md`](04_EQUIPMENT/WEAPONS_AND_MODS.md), [`04_EQUIPMENT/CYBERWARE_AND_GEAR.md`](04_EQUIPMENT/CYBERWARE_AND_GEAR.md), [`MELEE_AND_CAPTURE_MODS.md`](04_EQUIPMENT/MELEE_AND_CAPTURE_MODS.md), and [`VEHICLES_AND_PURSUIT_KITS.md`](04_EQUIPMENT/VEHICLES_AND_PURSUIT_KITS.md).
4. [`02_WORLD/CITY_BIBLE.md`](02_WORLD/CITY_BIBLE.md), [`LIVING_CITY_OPERATIONS.md`](02_WORLD/LIVING_CITY_OPERATIONS.md), [`EMERGENT_PERSONHOOD.md`](02_WORLD/EMERGENT_PERSONHOOD.md), [`02_WORLD/districts/`](02_WORLD/districts/), [`06_FACTIONS/FACTION_BIBLE.md`](06_FACTIONS/FACTION_BIBLE.md).
5. [`07_CASES/CASE_BOARD_PLAYER.md`](07_CASES/CASE_BOARD_PLAYER.md) for public leads. Only open a particular `07_CASES/keeper/CASE_XX.md` when that case is found or actively interlocks. Keep its solution hidden from players.
6. [`08_KEEPER/RUNNING_THE_CITY.md`](08_KEEPER/RUNNING_THE_CITY.md), [`CONSEQUENCE_ENGINE.md`](08_KEEPER/CONSEQUENCE_ENGINE.md), [`08_KEEPER/CAMPAIGN_SECRETS.md`](08_KEEPER/CAMPAIGN_SECRETS.md), and state templates before starting.

## Repository content

- **Eight distinct districts; 88 keyed, explorable locations** in [`02_WORLD/locations.json`](02_WORLD/locations.json), with district-facing local guides.
- **50 authored, connected cases**, each with an opening claim, underlying truth, three independent clues, two combat scenes, tactical pressure clocks, personal stakes, emerging-personhood observations, choices, fallout, and cross-case connections.
- **Full 3d6 rules** for creation, skills, investigation, advancement, health, ranged/melee tactics, weapon reliability and ammunition, two-action economy, cyberware, hacking, pursuit, social conflicts, and adversaries.
- **Four item/skill quality tiers:** Lower Quality, Standard, Rare, Exquisite; **two actions per combatant**, **two equipped close-combat techniques** and **two equipped ranged techniques** maximum.
- **Customizable equipment:** 28 ranged frames, 12 close weapons, 47 firearm mods, 18 melee/capture mods, 24 cyberware tiers, 32 field tools, 12 named vehicle platforms and 10 pursuit packages. All are grounded in the world’s maintenance, legal, cost and forensic systems.
- **Usable GM systems:** rumor/encounter tables, faction clocks, heat, investigation procedures, character sheet and persistent continuity templates.
- **Executable Python integrity checks** for cardinality, unique IDs, case references and 3d6 distribution (`python 10_TOOLS/validate.py`).

## What is public vs secret

`03_PLAYER/`, district descriptions, and `07_CASES/CASE_BOARD_PLAYER.md` are safe to show the table. **Never send files from `07_CASES/keeper/` or `08_KEEPER/CAMPAIGN_SECRETS.md` to players.** A Keeper running in chat should share only what characters plausibly know, then ask for their actions; the detective's choices and speech belong to the player.

## The emerging soul: core theme

Synthetics genuinely develop inner lives, attachments and responsibility over time, **not** because of a universal awakening signal or a player-granted upgrade. This is a grounded exploration of personhood through lived experiences, choice, and consequence. There is no Soul Point statistic. Their growing individuality, and whether the detective recognizes it, becomes visible in **decisions made under pressure and combat**. See [`EMERGENT_PERSONHOOD.md`](02_WORLD/EMERGENT_PERSONHOOD.md).

## Starting the campaign

**Current campaign:** Logan Brown's nine character-creation stages and Decisions 1–74 have been finalized and signed. The `09_STATE` files are authoritative; his true origin was fixed SYNTHETIC in D61 (only the player knows), and D73 establishes the NOCTURNE-15 accompanied him at creation (also not yet known to Logan). **His character is ready but no campaign has begun.** Begin a scene ONLY on a later separate explicit player START instruction. `PLAYER_GUIDE.md`, `QUICKSTART_BUILDS.md` and `03_PLAYER/STARTING_DETECTIVE.md` are generic optional guides for new PCs, NOT instructions to rebuild Logan. The optional opening is **CASE 01: The Unreturned Hand**, but may be declined, deferred or replaced with any player-led emerging situation. Read `08_KEEPER/OPENING_SCENE.md` only when such a start is authorized. Do not preselect Logan's actions or roll in advance.

## Run locally

Markdown and JSON are sufficient to run at a table or in chat. `python 10_TOOLS/validate.py` checks the reference repository. `python 10_TOOLS/roll.py 3d6` rolls the game's core check locally. No API key, account credential, paid service, or network connection is required to access this game material.

**License of this original campaign text:** for the creator's personal tabletop use and modification. References to outside works are descriptive inspirations only.

**Repository status:** Complete as a local Git-ready source archive for tabletop/chat play; it is **not** a deployed app. This GitHub repository is the connected canonical source archive for chat/tabletop play; it is not itself an autonomous application. The full archive includes Keeper-only spoilers for all 50 cases.
