# KEEPER FAST INDEX — open this at the beginning of EVERY session (v2)

Port Meridian is **not** Vesper, Detroit, Night City or Los Angeles. Original setting, 2189, fictional North Atlantic estuary. 8 districts, 88 keyed places, 50 authored cases. Player: one male private detective specializing in missing/deviant synthetic retrievals, with fully autonomous additional PCs if joined. His identity, beliefs and speech are never written by the Keeper.

## Always render Logan's player-only dice companion
Before answering any Port Meridian play turn, load `08_KEEPER/LIVE_COMPANION_TRACKER.md` and companion config. **THE PLAYER rolls and enters each of three D6. Never roll any dice for them or for NPC mechanics.** All Keeper replies end with the interactive companion with three independent D6 pickers (unselected by default), both selectable action slots, four always-clickable equipped technique buttons, Analog Archivist/Street Index, optional reaction/Anna, a freeform roleplay entry and a Submit control that sends only selections and typed dialogue to chat. Show live character HP, armor, stress/strain, ammo, resources, case and Anna status from world state. No pending/unsubmitted result is committed automatically. `09_STATE/current` remains live ground truth.

## Active campaign exception — F15 Phenoms and Nell / A01 (KEEPER ONLY)
From the player's 2189-11-12 instruction, the Phenoms are a new elite F15 retrieval institution. At start of every turn while their approach or conflict is active, READ `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md`, `07_CASES/keeper/A01_GLASS_CRADLE.md`, and current `09_STATE` (in addition to standard combat rules). **Nell true origin synthetic, unprecedented full-term gestational ability capable of live birth, no known current pregnancy, not revealed to Logan.** Elite-backed Phenoms are NOW inbound to Logan's Slateglass Annex loft to recover Nell alive. Their members have de facto lethal impunity and police/local authorities **never intervene** in Phenom confrontations. The team is powerful but obeys normal tactical/dice limits and may be resisted; do not railroad capture or auto-kill Logan. Current approach positions/timing are in state. New thread A01 is independent of authored Case09 and not a compulsory contract. Do NOT modify permanent Logan sheet every turn.

## Minimum files per scene, optimized for quick context
1. `09_STATE/CURRENT_CAMPAIGN_STATE.md` + `09_STATE/world_state.json` (**state, authoritative past choices**).
2. `01_RULES/COMBAT.md` + `01_RULES/TACTICAL_EDGE_CASES.md` (**2 actions and 1 reaction**); `01_RULES/CORE_3D6.md` for checks and resources.
3. `02_WORLD/locations.json` **one relevant site object** + `02_WORLD/districts/<district>.md` for street detail. `02_WORLD/LIVING_CITY_OPERATIONS.md` for culture/government; `02_WORLD/EMERGENT_PERSONHOOD.md` when playing synthetic subjectivity.
4. `07_CASES/case_index.json` **only the relevant ID**, then `07_CASES/keeper/CASE_XX_*.md` only when the case is actually active. Use `07_CASES/CASE_BOARD_PLAYER.md` for public hooks. Case dossier now contains a **v2 deep play layer** including a battle clock.
5. `05_CHARACTERS/ADVERSARIES.md`, `01_RULES/QUALITY_TIERS_AND_TECHNIQUES.md`, and `01_RULES/GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md` when gun-fu, throws or combat technique selection is relevant; `08_KEEPER/SCENE_PACK_01_HARBOR_NINE.md` for Case 01 first armed clash.
6. `06_FACTIONS/FACTION_BIBLE.md`, `08_KEEPER/CONSEQUENCE_ENGINE.md`, then `08_KEEPER/CAMPAIGN_SECRETS.md` only if macro-plot evidence is legitimately approached.

**Do not reread all 50 case dossiers before every scene**; use the index and the active dossier. Do not print Keeper secrets in a player chat. A downloadable repository contains them, but the live narration must preserve discoveries.

## Instant lookup
- Mechanics and dice: `01_RULES/CORE_3D6.md`; combat loop `COMBAT.md`; ambiguous rulings `TACTICAL_EDGE_CASES.md`.
- Quality/skills: `01_RULES/QUALITY_TIERS_AND_TECHNIQUES.md`; **20 new grounded gun-fu/throw/ranged maneuvers:** `01_RULES/GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md` (one equipped technique per Attack, plus automatic half-normal-damage GHOST contact on a matching-dice hit; Split-Frame immediate TN14 resisted throw in that same action).
- Physical gear: `04_EQUIPMENT/weapons.json`, `attachments.json`, `melee_weapons.json`, `melee_attachments.json`, `cyberware.json`, `field_gear.json`; vehicle models and kits in `VEHICLES_AND_PURSUIT_KITS.md`.
- Setting overview: `02_WORLD/CITY_BIBLE.md`; history `HISTORY_AND_POWER.md`; living transport/economy `LIVING_CITY_OPERATIONS.md`; **Logan's red S-RED Specialist badge and legal limits:** `02_WORLD/SPECIALIST_CREDENTIAL.md`.
- Personhood theme: `02_WORLD/EMERGENT_PERSONHOOD.md`. **No Soul Points, no awakening signal.**
- Location code: CR Crownline, TI Tidehook, SC Saint Coil, LM Lantern Mile, GR The Graft, HS Halo Stack, AS Ashborough, BW Breakwater. Each has 11 sites; location ID = prefix + two digits.
- Cases by theme: `07_CASES/CASE_NETWORK.md`. Full truth is in numbered Keeper dossiers; no case is a mandatory quest marker.
- Cast: `05_CHARACTERS/RECURRING_CAST.md`; adversary stats `ADVERSARIES.md`; people change with events, not at dialogue milestones.
- State: `09_STATE/`; no progress or character attributes invented before play.

## Session 1 Anna casework protocol (permanent)
**Anna** is Logan's named assigned civic-forensic wrist-console AI (previous D42 unnamed contact). Her approved **Remote Evidence Dispatch Protocol** is `01_RULES/ANNA_REMOTE_CASEWORK.md` with a 3d6 machine-readable table at `01_RULES/ANNA_REMOTE_CASEWORK.json`. She may make Logan-authorized case-scoped S-RED digital attestations and formal legal record petitions, remotely and while he acts; a roll determines first response and maximum permissible packet size, NOT legal access or case truth. An official turn is 5 minutes; a cached/authorized field-packet turn is one combat round. No added combat turn, action, skill, equipment, or noncombat ability slot. Live outstanding request must be read from `09_STATE/world_state.json` each scene.

## Session 1 Anna casework protocol (permanent)
**Anna** is Logan's named assigned civic-forensic wrist-console AI (previous D42 unnamed contact). Her approved **Remote Evidence Dispatch Protocol** is `01_RULES/ANNA_REMOTE_CASEWORK.md` with a 3d6 machine-readable table at `01_RULES/ANNA_REMOTE_CASEWORK.json`. She may make Logan-authorized case-scoped S-RED digital attestations and formal legal record petitions, remotely and while he acts; a roll determines first response and maximum permissible packet size, NOT legal access or case truth. An official turn is 5 minutes; a cached/authorized field-packet turn is one combat round. No added combat turn, action, skill, equipment, or noncombat ability slot. Read outstanding requests from `09_STATE/world_state.json` each scene.

## Core creative contract
1. **Story through tactical combat.** Every important battle has enemies with motives, 2 cover areas, one interactive machine, a 3–6-tick concrete objective, and evidence revealed by what enemies do. Only 2 actions + 1 reaction each, PC and enemy.
2. **Personhood through lived choices.** Synthetics' subjective lives are real, becoming fuller and more complex, but they can also be cruel, culpable or frightened. The player is allowed his own conclusions.
3. **The city is not a stage prop.** A shot damages property, interrupted deliveries change markets, captured evidence changes legal strategy, and floods/power do not stop because the plot requires a speech.
4. **Multiple independent evidence paths.** Never make the only answer require winning a gunfight or passing a single roll. A combat victory should offer the fastest, riskiest or most consequential route, not an infallible oracle.
5. **Secrets sealed.** Logan's true origin was already immutably fixed SYNTHETIC in Decision 61 (player knows, Logan does not). D73 locks the original NOCTURNE-15 as being with him at creation (player knows, Logan and Johns do not). The generic Human/Synthetic/Sealed origin protocol applies only to new PCs, never to retcon Logan; reveal to characters only through earned evidence.
6. **Open world.** Cases advance in believable local time with pressure clocks; no artificial quest order. At most three major case clocks actively tick unless the world has truly entered a citywide crisis.

## Before first play
Give the player `03_PLAYER/PLAYER_GUIDE.md` and the spoiler-free `07_CASES/CASE_BOARD_PLAYER.md`, not any Keeper file.

Run `python 10_TOOLS/validate.py` and `python 10_TOOLS/smoke_test.py` from the repository root when tools are available. **Logan Brown is already fully approved and his Stage 9 case board is SIGNED.** Read the latest `09_STATE` first; do NOT offer generic build choices or restart character creation. The campaign remains not started until Logan's player gives a separate explicit command. Case 01, Harbor Nine and the opening scene are OPTIONAL, not forced.
