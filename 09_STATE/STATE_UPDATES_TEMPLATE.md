# KEEPER SESSION CHECKPOINT TEMPLATE — ONE LIVE FILE ONLY

**Player-approved 2026-11-17 policy.** The ONLY file normally updated during an active Port Meridian session is `09_STATE/CURRENT_CAMPAIGN_STATE.md`. It is the single authoritative living snapshot for the next chat. **Do not update `world_state.json`, permanent character sheets, NPC sheets, archives, or other files just because a turn ended.** The existing `09_STATE/world_state.json` is explicitly **FROZEN** as a detailed historical snapshot at the migration. Its old resources/scenes/clocks are not current after the checkpoint. User-authorized *out-of-game* lore/rules maintenance is separately allowed.

## When to write

**Keep routine game events in the ongoing chat**, including die faces, paid/free actions, ammo, HP, NPC turns and local movement. No automatic GitHub write after every action, round, narrative reply or lore clarification. Write the one handoff **once at the end of the session**, or earlier **only when the user explicitly asks for a cross-chat checkpoint**. Never treat a chat summary as a verified repository write.

## Before the ONE save

1. Re-fetch current handoff from `main` to get its current SHA. Reconcile with all newer actually resolved chat turns and the user's explicit amendments. No earlier frozen JSON field can overwrite newer live facts.
2. Confirm combat economy, die ownership and exact current player turn: two paid actions/one reaction/free normal movement, Fastflow named zones E/C/M/F, real doors/LOS/cover, Logan one shared actual 3d6 for all legal paid attacks within a single turn, −2 second attack, independent GHOST and critical, wounds/ammo/Strain. Current Phenom PH01–04 Keeper NPC dice permission stays limited to that encounter. No out-of-game act advances time.
3. Check important NPC lives, conditions, locations, beliefs, knowledge sources, agendas; important player bonds; what clues were acquired and their provenance/grade/custody; faction response, accepted vs unaccepted contracts, Anna petitions, exact clock triggers and due events. Include evolving arcs, not just mechanical numbers.
4. Preserve fixed user creation, secrets, relationship history and actual resolved outcomes. Unknown is **unknown**; do not retroactively solve an unsolved secret, invent a debt/pregnancy or assume a Phenom/Case09 crossover.

## Replace the current handoff with these short sections

```markdown
# CURRENT CAMPAIGN STATE — SOLE LIVE SESSION HANDOFF
Session: ... | Last actual in-world time: ... | Site/district: ... | Round/current actor: ...
Last update: session end / player requested checkpoint; out-of-game saves do not advance time.

## Immediate physical scene
Where Logan and others actually are; named open/blocked/vertical zones, LOS/cover, known threats, one live objective and next decision. No impossible movement.

## Logan live HUD / turn
Exact HP/max, Defense, Guard, Protection, injuries/penalties, Stress/Strain, held weapon, ammo loaded/spares, credits, equipment, paid action count, free movement, reaction preference/ready, attack triplet if shared same turn and already submitted, any pending Push/roll.

## NPCs / companions / active fronts
Alive/Down status, HP/P/ammo where known to Keeper, positions, actor turn/reaction, autonomous objectives, next plausible action, limited knowledge and source. Record 0–3 grounded offscreen fronts with last action and actual next time/knowledge trigger.

## Current cases and proof
Accepted/unaccepted, pressure/clock and real trigger, independently reachable leads, important evidence (Rumor/Found/Corroborated/Contaminated/Verified) source/custody, Anna pending/fulfilled requests and their due times; distinguish separate cases until earned bridge.

## Consequences, bonds and city
Who was harmed, protected, witnessed what, what institution knows, faction responses, persistent property/inventory changes, deepened or strained relationships, promises/obligations and unresolved personal questions. Keep continuity without an exhaustive dialogue transcript.

## Keeper-only reveal POINTERS
Reference relevant sealed character/origin/case files without displaying them as Logan's own knowledge. Separate actual truths, claims, Logan observations and unknowns.

## Recent outcomes and resume cue
Brief significant completed beats; explicitly don't replay prior turns. One immediate playable question, exact remaining action/reaction, no forced Logan intent.
```

## Save and verify — exactly one GitHub update

Send ONE `github_update_file` for `09_STATE/CURRENT_CAMPAIGN_STATE.md` on `main` using the latest blob SHA. Re-fetch THAT file only; compare exact content, last actual timestamp, actor, HP/ammo/credits, active clocks, bonds, evidence and current decision. If the write fails, disclose that the handoff remains unsaved and offer a compact in-chat checkpoint. Do not pretend `world_state.json` was synchronized and do not create per-session archives just to clear a recent event tail.

## During play

Read first `CURRENT_CAMPAIGN_STATE.md`, the narrative protocol `08_KEEPER/LIVING_STORY_AND_ONE_FILE_PROTOCOL.md`, and only narrow source references needed. The Keeper autonomously drives the city, NPCs, credible twists and changing stakes; Logan's player chooses all Logan decisions and dialogue. A case may branch/reframe/transform/finish naturally. Every substantive in-world reply gives consequences and meaningful forward motion; never force a random twist, time advance or clock tick per message. Unresolved threads persist until real events resolve them.

**Avoid:** double/triple saves, rewriting signed sheets during routine play, rereading frozen JSON for active HP after a newer handoff, dropping material clues, playing NPCs as omniscient, inventing a third action, automatic capture or pregnancy, or announcing secrets prematurely.
