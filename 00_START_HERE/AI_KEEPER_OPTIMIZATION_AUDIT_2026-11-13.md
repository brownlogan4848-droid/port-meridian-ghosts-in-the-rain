# Port Meridian — AI Keeper Repository Optimization Audit
**Repository:** `brownlogan4848-droid/port-meridian-ghosts-in-the-rain` | **Branch:** `main` | **Performed:** 2026-11-13 (out of game)
**Live campaign preserved:** S01-047, 2189-11-12 07:25:27, Session 1 Round 4 Logan's initiative. No in-world time/HP/ammo/case clocks advanced by this repository maintenance. Finalized nine character creation stages and Decisions 1–74 remain authoritative and signed.

## Problem found: slow startup and mutually stale instructions
- The former `09_STATE/CURRENT_CAMPAIGN_STATE.md` was **188,416 characters** of cumulative overlapping scene handoffs. Reading it as a required first step cost context/time and exposed obsolete "next roll" assertions.
- The former `09_STATE/world_state.json` was **346,697 characters**, including **53 complete cumulative session events**, an oversized current scene with chronological notes and old Round1/2 snapshots, and unchanged detailed character creation.
- Old README, fast index, bootstrap, combat-story procedure and companion guidance included historical unstarted-campaign claims, duplicate Anna sections or an unconditional prohibition on NPC dice. User had since explicitly authorized the current encounter's fair Keeper Phenom dice and the one-roll-per-Logan-Attack-turn rule.
- The current character ledger is large by design and should not be read or edited for a routine attack, cover decision or ammo change.

## Changes implemented and saved
| Source | New purpose / behavior | Size outcome |
| --- | --- | --- |
| `AGENTS.md` (NEW) | Root AI discovery entry point: minimal read route, player agency, action economy, one shared 3d6, scoped Phenom NPC RNG, secrets and save policy | ~6.3KB |
| `09_STATE/CURRENT_CAMPAIGN_STATE.md` | **Active replace-on-progress handoff**, current Round4 roles/stats, resources, scene and pending decision; historical content not repeated | **188,416 → 10,794 chars (94% smaller)** |
| `09_STATE/world_state.json` | Active-only current scene and Round4 combat fields; original decisions, full primary PC and case facts kept; session event log limited to recent five with archive index | **346,697 → 162,888 chars (53% smaller)** |
| `09_STATE/ARCHIVE/SESSION_01_HANDOFF_THROUGH_S01-047.md` (NEW) | Exact previous full cumulative handoff preserved | Historical, not startup |
| `09_STATE/ARCHIVE/SESSION_01_EVENTS_THROUGH_S01-042.json` (NEW) | First **48** structured event records preserved, with original complete rolls/fields; five most recent remain live | Historical |
| `09_STATE/ARCHIVE/SCENE_S01-047_FULL_PRECOMPACTION.json` (NEW) | Original entire 51KB scene object saved unchanged before active-scene compaction | Historical |
| `00_START_HERE/KEEPER_FAST_INDEX.md`, `KEEPER_BOOTSTRAP.md`, root `README.md` | Minimal topic-driven lookup, active-session rather than start gate, no blind fetching of 50 dossiers | Updated |
| `01_RULES/CORE_3D6.md`, `COMBAT.md`, `TACTICAL_EDGE_CASES.md`, `GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md` | Clarified user-approved free normal move, exactly two paid actions/one reaction, one Logan Attack triplet reused twice per turn, individual second-Attack −2, independent crit/GHOST costs, scoped Phenom NPC roll exception | Synchronized |
| `08_KEEPER/LIVE_COMPANION_TRACKER.md`, `LIVE_COMPANION_CONFIG.json`, `COMBAT_STORY_PROCEDURE.md`, `OUTPUT_FORMAT.md` | Fast snapshot for HUD, corrected dice ownership, dynamic data, no obsolete rooftop roll or preselected sample resources, no Move as paid slot | Synchronized |
| `08_KEEPER/PHENOMS_NELL_ASSET_RECOVERY.md`, `07_CASES/keeper/A01_GLASS_CRADLE.md` | Identified original approach timeline as HISTORY; current positions must come from active state, not arrival prologue | Added front warnings only; protected content unchanged |
| `00_START_HERE/AUDIT_AND_READINESS.md` | Historical pre-start audit marked clearly NOT current campaign status | Preserved history |
| `09_STATE/STATE_UPDATES_TEMPLATE.md` | Replace current handoff, append short event tail, verify immutable archive before rollover, save both live sources, never edit signed sheet after every message | Updated |
| `10_TOOLS/validate.py`, `smoke_test.py` | Added active-state/scene alignment, 3d6 shared-attack config, free move, action economy, archive counts, compact handoff and hidden D61 integrity checks | Source updated |

## Integrity checks actually performed
**Through authenticated GitHub fetches on `main` (not claims of executing Python scripts):**
- Git tree fetched recursively without truncation: **133 tracked file objects** at final verification (plus directory tree nodes), including **50** numbered Keeper case dossiers, **8** keyed district dossiers and the complete active-state/archival structure.
- All **50/50** numbered `CASE_01`–`CASE_50` dossiers fetched. All have the 12 established original/v2 sections checked. Across all files, **183/183** explicit local `CASE_*.md` cross-reference links resolve. No missing case dossiers or required sections were found.
- Valid JSON parsed in 10 structured catalog/config sources; unique IDs verified in eight item/case/location catalogs. Counts: **88 locations**, **50 cases**, **28 ranged weapon frames**, **47 firearm mods**, **12 melee weapon frames**, **18 melee attachments**, **24 cyberware entries**, **32 field tools**. Checked case cross-links, site ID/name references and location-backed case IDs, no invalid references found.
- Root README links all resolve to tracked files/directories. Root `AGENTS.md` and all core AI first-read sources exist.
- **Archive equality verified before truncation:** all 48 archived structured events exactly matched the corresponding former original JSON objects, and the archived full scene snapshot exactly matched the former current scene. Full historical Markdown was saved intact. Post-change checks: archive48 + live5 = **53 total**; scene `S01-047`, world clock timestamp, Round4/current Logan actor and signed D1–74 still agree. User-approved one-roll configuration and zero-action-cost normal movement verified in companion config.
- `.gitignore` excludes common local credentials (`.env`, `*.key`, `*.pem`); this is not a claim that every committed byte was scanned for secrets.

**Verification limitation:** The Python test source files were updated and their linked invariants inspected, but the repository is private and no checkout was made in the execution runtime. Therefore **`python 10_TOOLS/validate.py` and `python 10_TOOLS/smoke_test.py` have NOT been executed against a local clone during this audit**. Run those commands from the repository root when a checkout is available; do not claim a green CI run without evidence. Structural connector checks above are separate and completed.

## Optional external ChatGPT Project Instructions

The separately provided older 24KB companion/project-instructions file still has historical wording saying NPC dice must always be user-owned and Logan must roll each attack separately. It was **not changed automatically outside the repository**. A concise, up-to-date replacement has been added at `00_START_HERE/CHATGPT_PROJECT_INSTRUCTIONS_FAST.md` for manual use in ChatGPT Project Settings; this avoids competing high-priority instructions and removes unnecessary repeated creation details. Saving it to GitHub does **not** alter ChatGPT Project Settings.

## Maintenance rules for future sessions
1. First `09_STATE/CURRENT_CAMPAIGN_STATE.md`, then specific rules/docs via `00_START_HERE/KEEPER_FAST_INDEX.md`. Fetch full `world_state.json` only for precision and writes.
2. When an in-world decision changes state, **update and verify both live files**; keep current handoff about the current scene only, not a transcript.
3. When the structured event tail exceeds ~12 events, create and verify a new immutable bounded event archive FIRST, then trim `session_events` and update `session_event_history` counters/pointers. Never delete event history before full integrity verification.
4. Do not edit the signed permanent character sheet until a significant lasting change at session end or the user's explicit request. Keep active moment-to-moment wound, ammo, money and NPC details solely in live JSON.
5. Default player-owned dice remain; Keeper-generated fair NPC faces are authorized for only the **current PH01–04 encounter**. User-owned Logan attacks: exactly ONE shared natural3d6 per turn across legal paid attacks, with separate calculation, critical, GHOST and physical consequences. Ordinary movement free6m/3m per actor, still two paid actions plus one reaction.
6. Historical readiness documents, opening scenes, original pre-compact handoff and archived original scene are **NOT current instruction sources**. Protected truths remain sealed; no case is forced; no magic NPC knowledge or automatic police interference in Phenom operations.
7. Periodically run actual local `validate.py` and `smoke_test.py`, and manually review any failures before making historical record edits.

This audit tested navigability, reference integrity, source consistency and live-state preservation. It does not prove every future roll, tactical judgment or narrative choice is correct, and no deployment/app or background automation was created.
