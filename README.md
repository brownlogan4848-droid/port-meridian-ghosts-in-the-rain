# PORT MERIDIAN: GHOSTS IN THE RAIN
### A complete noir investigation / tactical 3d6 tabletop roleplaying game

**Status:** Core campaign reference, version **2.0**. **Setting:** Port Meridian, North Atlantic reclamation zone, **2189**. **Primary role:** One independent human-presenting private detective licensed to retrieve synthetic workers deemed *deviant*, with room for additional equally autonomous player characters. **Genre:** rain-soaked techno-noir, institutional horror, corporate feudalism, class conflict, black-market medicine, debt, intimate synthetic personhood, practical brutal combat.

> Someone paid you to find a missing machine. You know how to do that. What nobody taught you was how to tell the difference between recovering property and kidnapping a person.

This is an **original world and ruleset**, inspired by the moral tensions, restrained high technology, power structures, atmosphere and investigative play of cyberpunk fiction. Port Meridian is **not** the city or continuity of any licensed videogame or film. Neither supernatural powers nor teleportation exist.

## Keeper / AI fast start (active Session 1)

**This campaign is ALREADY UNDERWAY.** For an AI Keeper, fetch **[`09_STATE/CURRENT_CAMPAIGN_STATE.md`](09_STATE/CURRENT_CAMPAIGN_STATE.md) FIRST**, the sole live session handoff; then **[`AGENTS.md`](AGENTS.md)** for routing and authority. Use [`00_START_HERE/KEEPER_FAST_INDEX.md`](00_START_HERE/KEEPER_FAST_INDEX.md) to locate the *specific* rule, opponent, character, case or location needed. For the living story use [`08_KEEPER/LIVING_STORY_AND_ONE_FILE_PROTOCOL.md`](08_KEEPER/LIVING_STORY_AND_ONE_FILE_PROTOCOL.md), and for normal combat the [`Fastflow v3 quick card`](01_RULES/COMBAT_FASTFLOW_QUICK_CARD.md). **The old `world_state.json` is a frozen historical snapshot, NOT live current values.** **Do not reread all 50 case dossiers or the long signed character sheet each turn.**

- Full protocols are in [`00_START_HERE/KEEPER_BOOTSTRAP.md`](00_START_HERE/KEEPER_BOOTSTRAP.md).
- If you use separate **ChatGPT Project Instructions** outside GitHub, a short, updated, paste-ready version is [`00_START_HERE/CHATGPT_PROJECT_INSTRUCTIONS_FAST.md`](00_START_HERE/CHATGPT_PROJECT_INSTRUCTIONS_FAST.md). The repository cannot automatically change your Project Settings.
- Rulebooks are in `01_RULES/`; active Phenom dossier is `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md` and `07_CASES/keeper/A01_GLASS_CRADLE.md`.
- The previous huge accumulating handoff and earlier scene/event records have been preserved verbatim in `09_STATE/ARCHIVE/`, referenced by `world_state.session_event_history`. **Only the live handoff is updated at session end or player-requested cross-chat checkpoint**. Routine turns live in chat; the old JSON event tail is frozen historical context.
- Logan's two paid actions, one reaction, free normal movement, ONE shared natural3d6 across all his legal attack actions in a turn, per-attack second-action penalty/critical/GHOST, and the **scoped Phenom NPC Keeper dice exception** are the active user-approved rules. They override superseded pre-start examples. Player continues rolling every Logan check.

## Repository content

- **Eight distinct districts; 88 keyed, explorable locations** in [`02_WORLD/locations.json`](02_WORLD/locations.json), with district-facing local guides.
- **50 authored, connected cases** containing starting claims, truths, three independent clue routes, **possible** combat conflicts, clocks, stakes, personhood observations, choices, fallout and cross-links. Cases branch/evolve/resolve organically; planned encounters are not mandatory.
- **Full 3d6 rules** for creation, skills, investigation, advancement, health, ranged/melee tactics, weapon reliability and ammunition, two-action economy, cyberware, hacking, pursuit, social conflicts, and adversaries.
- **Four item/skill quality tiers:** Lower Quality, Standard, Rare, Exquisite; **two actions per combatant**, **two equipped close-combat techniques** and **two equipped ranged techniques** maximum.
- **Customizable equipment:** 28 ranged frames, 12 close weapons, 47 firearm mods, 18 melee/capture mods, 24 cyberware tiers, 32 field tools, 12 named vehicle platforms and 10 pursuit packages. All are grounded in the world’s maintenance, legal, cost and forensic systems.
- **Usable GM systems:** rumor/encounter tables, faction clocks, heat, investigation procedures, character sheet and persistent continuity templates.
- **Executable Python integrity checks** for cardinality, unique IDs, case references and 3d6 distribution (`python 10_TOOLS/validate.py`).

## What is public vs secret

`03_PLAYER/`, district descriptions, and `07_CASES/CASE_BOARD_PLAYER.md` are safe to show the table. **Never send files from `07_CASES/keeper/` or `08_KEEPER/CAMPAIGN_SECRETS.md` to players.** A Keeper running in chat should share only what characters plausibly know, then ask for their actions; the detective's choices and speech belong to the player.

## The emerging soul: core theme

Synthetics genuinely develop inner lives, attachments and responsibility over time, **not** because of a universal awakening signal or a player-granted upgrade. This is a grounded exploration of personhood through lived experiences, choice, and consequence. There is no Soul Point statistic. Their growing individuality, and whether the detective recognizes it, becomes visible in **decisions made under pressure and combat**. See [`EMERGENT_PERSONHOOD.md`](02_WORLD/EMERGENT_PERSONHOOD.md).

## Campaign status and optional new characters

Logan Brown's nine creation stages and Decisions 1–74 are completed, approved and signed. **Session 1 is ACTIVE** and current events have already advanced to an in-world scene; no further start authorization is necessary for continuing the campaign. The current action prompt, wounds, money, ammo, locations, case clocks and NPC knowledge are in the two live state files, NOT in pre-session examples. His true D61 origin remains concealed in character, D73 weapon provenance sealed to his knowledge. Do not rebuild Logan or force a Case01 acceptance. Generic optional new PCs can still use `03_PLAYER/CHARACTER_CREATION.md` and `STARTING_DETECTIVE.md`. `08_KEEPER/OPENING_SCENE.md` is archived preparation for a first scene, **not** a repeatable active-scene prompt.

## Run locally

Markdown and JSON are sufficient to run at a table or in chat. `python 10_TOOLS/validate.py` checks the reference repository. `python 10_TOOLS/roll.py 3d6` rolls the game's core check locally. No API key, account credential, paid service, or network connection is required to access this game material.

**License of this original campaign text:** for the creator's personal tabletop use and modification. References to outside works are descriptive inspirations only.

**Repository status:** Complete as a local Git-ready source archive for tabletop/chat play; it is **not** a deployed app. This GitHub repository is the connected canonical source archive for chat/tabletop play; it is not itself an autonomous application. The full archive includes Keeper-only spoilers for all 50 cases.
