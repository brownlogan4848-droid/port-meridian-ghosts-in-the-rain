# KEEPER FAST INDEX — which file answers which question

Read `09_STATE/CURRENT_CAMPAIGN_STATE.md` first, then `AGENTS.md` for the play contract. Use this table to open only the one or two sources a reply actually needs. Don't load all 50 case dossiers for a routine turn.

## Startup
1. `09_STATE/CURRENT_CAMPAIGN_STATE.md`: the live scene, resources and pending decision. Its scene and timestamp outrank older memory.
2. `08_KEEPER/LIVING_STORY_AND_ONE_FILE_PROTOCOL.md` for any in-world reply; `01_RULES/COMBAT_FASTFLOW_QUICK_CARD.md` for any fight.
3. Phenoms or Nell in play: `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md` plus `07_CASES/keeper/A01_GLASS_CRADLE.md`.
4. During play keep changes in chat; at session close or a requested checkpoint write only the live state file.

## Lookup table
| Need | Minimum source |
| --- | --- |
| **Current location, pending action, live HUD** | `09_STATE/CURRENT_CAMPAIGN_STATE.md` |
| **Routine combat turn** | `01_RULES/COMBAT_FASTFLOW_QUICK_CARD.md`; disputes `01_RULES/COMBAT_FASTFLOW_V3.md` |
| **Initiative, attacks, armor, reactions, movement, Guard, wounds** | `01_RULES/COMBAT.md`; ambiguity `01_RULES/TACTICAL_EDGE_CASES.md` |
| **Equipped gun-fu and GHOST Twin-Strike** | `01_RULES/GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md`, `04_EQUIPMENT/LOGAN_NOCTURNE_15_SIGNATURE_PISTOL.md` |
| **Check, Push, strong success, natural 18** | `01_RULES/CORE_3D6.md` |
| **Building a fight that matters** | `08_KEEPER/COMBAT_STORY_PROCEDURE.md` |
| **Companion, dice entry, action slots, techniques** | `08_KEEPER/LIVE_COMPANION_TRACKER.md` + `LIVE_COMPANION_CONFIG.json` |
| **Reply shape** | `08_KEEPER/OUTPUT_FORMAT.md` |
| **NIGHTSHADE-9 car, summon and routing roll** | `04_EQUIPMENT/LOGAN_NIGHTSHADE_9_SIGNATURE_VEHICLE.md` |
| **Logan's stats, techniques, gear, background** | `09_STATE/LOGAN_BROWN_CHARACTER.md`; how a choice was made `09_STATE/ARCHIVE/LOGAN_BROWN_CREATION_LOG_D1-D74.md`; protected origin `08_KEEPER/LOGAN_BROWN_ORIGIN_LOCK_D61.md` |
| **Nell** | public sheet `05_CHARACTERS/NELL_COMPANION_CHARACTER.md`; Keeper-only `08_KEEPER/NELL_COMPANION_SEALED_PROFILE.md` |
| **Phenoms and the Nell retrieval** | `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md`, `07_CASES/keeper/A01_GLASS_CRADLE.md` |
| **Case 09, case pressure, Anna petitions** | live state file for current status; `07_CASES/keeper/CASE_09_A_MEMORY_OF_RAIN.md`; `01_RULES/ANNA_REMOTE_CASEWORK.md` for the rules |
| **Other cases or the public case board** | `07_CASES/case_index.json`, then one matching `07_CASES/keeper/CASE_XX_*.md`; player-safe `07_CASES/CASE_BOARD_PLAYER.md` |
| **District, site, streets** | one `02_WORLD/districts/*.md` and a record from `02_WORLD/locations.json`; overview `02_WORLD/CITY_BIBLE.md` |
| **Texture of daily life** | `02_WORLD/CULTURE_AND_EVERYDAY_LIFE.md`, `02_WORLD/LIVING_CITY_OPERATIONS.md` |
| **Faction or cast motive, city impact** | `06_FACTIONS/FACTION_BIBLE.md`, `05_CHARACTERS/RECURRING_CAST.md`, `08_KEEPER/CONSEQUENCE_ENGINE.md` |
| **Campaign-wide secrets** | `08_KEEPER/CAMPAIGN_SECRETS.md` (Keeper only) |
| **Weapons, mods, cyberware, vehicles** | one relevant `04_EQUIPMENT/*.json` or equipment reference; don't load every catalog |
| **Something that happened earlier in Session 1** | `09_STATE/ARCHIVE/` (history only, never current values) |
