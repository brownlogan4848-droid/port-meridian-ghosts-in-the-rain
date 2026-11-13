# KEEPER FAST INDEX — minimal retrieval router (active campaign)

**First read `09_STATE/CURRENT_CAMPAIGN_STATE.md`** (current playable snapshot, compact). Do not load all rules, 50 case dossiers or the ~135KB signed character sheet for a routine combat turn. For any actual state calculation/update, fetch `09_STATE/world_state.json` and treat `current_scene`, `primary_pc`, `phenom_operations`, `case_status`, and `active_scene_clocks` as canonical.

## 30-second Keeper startup
1. Read `AGENTS.md` **or this router**, and `09_STATE/CURRENT_CAMPAIGN_STATE.md`. Its scene and timestamp outrank older conversation memory.
2. If combat/attack: read `01_RULES/COMBAT.md` and `01_RULES/GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md` (if using named techniques), `01_RULES/TACTICAL_EDGE_CASES.md` only for ambiguous edge cases. For 3d6/Push, `01_RULES/CORE_3D6.md`.
3. If Phenoms/Nell: read `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md` plus the active `07_CASES/keeper/A01_GLASS_CRADLE.md`. Skip Case01, other cases, and generic NPC bibles unless now relevant.
4. If exact status/evidence/credit/position changes: fetch full `world_state.json`, calculate and write BOTH it and the **overwritten compact** handoff. Verify. Only edit signed `LOGAN_BROWN_CHARACTER.md` for lasting changes at session end or specific player request.

## Which file answers which question?
| Need | Minimum source |
| --- | --- |
| **Current location, action pending, live HUD** | `09_STATE/CURRENT_CAMPAIGN_STATE.md` → `world_state.json.current_scene` / `primary_pc` only if precision needed |
| **Initiative, attacks, armor, reactions, movement, Guard, wounds** | `01_RULES/COMBAT.md`; ambiguity: `TACTICAL_EDGE_CASES.md` |
| **Equipped gun-fu and GHOST Twin-Strike** | `01_RULES/GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md`, `04_EQUIPMENT/LOGAN_NOCTURNE_15_SIGNATURE_PISTOL.md` |
| **Check, Push, strong success, natural18** | `01_RULES/CORE_3D6.md` |
| **Interactive footer, dice, action slots, techniques** | `08_KEEPER/LIVE_COMPANION_TRACKER.md` + `LIVE_COMPANION_CONFIG.json` |
| **Logan creation decisions D1–74 and lasting facts** | `09_STATE/LOGAN_BROWN_CHARACTER.md` (only when needed); protected origin `08_KEEPER/LOGAN_BROWN_ORIGIN_LOCK_D61.md` |
| **NPC Phenoms and Nell threat secrets** | `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md` and `07_CASES/keeper/A01_GLASS_CRADLE.md` |
| **Case09 evidence, case pressure, Anna petitions** | `world_state.json.case_status["09"]`, `pending_ai_requests`, `07_CASES/keeper/CASE_09_A_MEMORY_OF_RAIN.md`, `01_RULES/ANNA_REMOTE_CASEWORK.md` |
| **Other cases or public case board** | `07_CASES/case_index.json` then one matching `07_CASES/keeper/CASE_XX_*.md`; safe public `CASE_BOARD_PLAYER.md` |
| **District / site / streets** | one matching `02_WORLD/districts/*.md` and a record from `02_WORLD/locations.json`; overview `CITY_BIBLE.md` |
| **Faction/cast motive, city impacts** | `06_FACTIONS/FACTION_BIBLE.md`, `05_CHARACTERS/RECURRING_CAST.md`, `08_KEEPER/CONSEQUENCE_ENGINE.md` |
| **Weapons, mods, cyberware and vehicles** | one relevant `04_EQUIPMENT/*.json` or one relevant equipment reference; don't load every catalog |
| **Previous scenes or old dice** | `world_state.session_event_history.archive_files`; archived handoff under `09_STATE/ARCHIVE/`. NOT active instructions |

## Nonnegotiable game rules
- Campaign already **ACTIVE**; Logan Brown's nine creation stages and Decisions 1–74 are APPROVED. This is **original Port Meridian 2189**, not Vesper or licensed continuity. Don't restart Logan, force Case01, decide his choices, make him reveal hidden truths or invent another origin.
- Every combatant has exactly **two paid actions and one reaction**, plus up to **6m FREE normal movement** per turn (3m difficult) shared across the whole turn; Sprint is paid 10m total. Cover, LOS, equipment handling, range, threats and time remain real.
- **Logan player submits ONE 3d6 per combat turn for his legal paid Attack actions**. Reuse those SAME faces for a second attack in the same turn with **−2 to that Attack**, per-action skill, technique and target; successful natural18/qualifying GHOST are evaluated per successful legal attack, each costing real ammo and Strain when appropriate. Independent other checks require their own appropriate dice; no carried turn roll. 
- **Current Phenom encounter NPC dice exception:** player explicitly authorized the Keeper to roll cryptographically fair, recorded individual d6 for PH01–PH04. Logan dice stay player-owned. Outside that scope, consult the default dice ownership rule, don't presume automatic global authority.
- Combat causes **consequential evidence, rescue, relationships, damage, witness knowledge and faction response**, not just HP losses. Three independent evidence paths per case. No automatic police response to Phenoms. The Phenom approach clock is **completed at4/4**, not a 5th stage.
- **Secrets stay Keeper-only**: Logan true synthetic origin (character unaware), unique NOCTURNE provenance (unearned), Nell true synthetic/gestational potential (unknown to Logan), NOT confirmed pregnant, Phenom patron identities and wafer details only if earned. Case09 is separate from A01 unless real evidence links them.

## Save efficiently without deleting history
`CURRENT_CAMPAIGN_STATE.md` is **REPLACE-ON-PROGRESS** active scene only, not an accumulating log. `world_state.json` keeps recent events plus **immutable archive pointers**. For rollover, create/verifiably compare a historical archive first and then rotate older events. Old full handoff and full original scene precompact snapshot were archived at S01-047. Never treat old archive positions or a historic "campaign not started" sentence as the current game state. Both live files are written after meaningful game advances and verified on `main`; no permanent character ledger re-save every message. Non-game repository maintenance must not advance in-world time.

## Output requirements
Vivid, grounded, ruthless, player-driven techno-noir; each fight advances investigations and alters consequences. Stop on Logan's decisions and required player checks. Append the ALWAYS-ON interactive companion at the **absolute bottom** of every Keeper reply: live HUD, three independently selectable D6, separate free move, two paid action slots, FOUR named equipped techniques, one reaction, abilities/Anna, optional freeform and functioning Submit. Use `08_KEEPER/LIVE_COMPANION_TRACKER.md` for implementation. Do not show private spoilers in player narration.

**For deeper Keeper protocol:** `00_START_HERE/KEEPER_BOOTSTRAP.md`. **For root agent behavior:** `AGENTS.md`. **For structure-only checks:** `python 10_TOOLS/validate.py && python 10_TOOLS/smoke_test.py` when local files are available.
