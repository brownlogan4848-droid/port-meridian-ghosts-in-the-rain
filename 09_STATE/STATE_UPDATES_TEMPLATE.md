# Keeper live-state update and archive protocol (post-S01-047)

**Authoritative live files (updated together, only on meaningful game progress):**
1. `09_STATE/world_state.json`: exact PC, current scene/combat actor/actions, NPC positions and HP/ammo, case state, pending Anna petitions, clocks, short recent structured `session_events` tail and `session_event_history` archive pointers.
2. `09_STATE/CURRENT_CAMPAIGN_STATE.md`: **SMALL active Keeper handoff**, replace live facts instead of prepending one old scene after another. Aim ~4–12KB. The primary first-read for other AI Keepers.

**Do NOT rewrite** `09_STATE/LOGAN_BROWN_CHARACTER.md` each message. Signed creation Decisions 1–74 and immutable facts are preserved there and in world state. Edit only on meaningful lasting session-end changes or explicit user direction. Never rewind campaign time from pre-start readme or earlier archives. Out-of-world repository maintenance does not advance in-world time.

## Before any save
- Read current world state on `main` and verify active `scene_id` / time, actor, round, current HP/ammo/Strain/conditions, equipment and factions; use current user action, not an outdated context summary.
- Confirm exact 2 paid actions / 1 reaction per actor; one 6m free move per actor per turn; Logan **one user 3d6** reused across both legal paid attack actions in that turn but with separate modifiers and second-attack −2. Natural critical/GHOST can occur on each separate successful attack; each contact costs its own Strain/cartridges. For active Phenom PH01–04 current encounter, Keeper may cryptographically fairly roll their dice and must log actual faces; Logan's dice remain player-supplied.
- Respect physical reach/cover/line of sight, timing, enemy knowledge, and whether a die/check was genuinely necessary. Preserve sealed identities and only earned evidence.
- Calculate independent consequences: HP, armor wear, magazine counts, actual shots, Strain/Stress, conditions, legal witness knowledge, property, clocks and NPC autonomous movement. Keep case pressure and Phenoms' completed 4/4 **approach** clock distinct.

## Append one structured event to machine JSON only
```yaml
scene_id: S01-048               # unique, later than current
in_world_timestamp: "2189-11-12T07:25:xx"
player_action_exact: "<verbatim user action or dice>"
event_type: "<short stable event type>"
description: "<physically adjudicated facts only>"
rolls: []                      # [{actor, purpose, dice:[d1,d2,d3], natural, modifiers, total, TN_or_Defense, outcome, roll_owner}]
combat:
  round: 4
  actor: "Logan Brown"
  actions_spent: []
  reactions_spent: []
  positions_before_after: []
  hp_ammo_armor_strain_effects: []
world:
  locations_changed: []
  clocks_changed: []
  witnesses_and_observers: []
  evidence_and_custody: []
  legal_faction_effects: []
new_verified_evidence: []
new_disputed_claims: []
open_questions_and_next_pressure: []
immutable_starting_choices_preserved: true
```

Keep `world_state.current_scene` about **the CURRENT scene ONLY**; concise `note` and next-actor prompt, not repeated every previous turn. Finished detailed snapshots can go in `09_STATE/ARCHIVE/` before compaction.

## Lossless rolling event archive
The live JSON intentionally keeps approximately **5–12 most recent** session events. When a new event would make the live array too long:
1. Gather oldest events to archive. Save an immutable versioned file such as `09_STATE/ARCHIVE/SESSION_01_EVENTS_S01-048_TO_S01-060.json` including every original full event verbatim and chronological boundaries.
2. RE-FETCH and verify exact serialized event equality and count before trimming the live tail.
3. Update `world_state.session_event_history.archive_files`, `archived_event_count`, `live_tail_count` and `total_events_preserved` in the same world-state save that trims the archived events.
4. Never drop logs, actual rolls, evidence custody or protected truths just to save tokens. Older history is for targeted retrieval, NOT the startup path. At S01-047 the first **48** records were already archived in `SESSION_01_EVENTS_THROUGH_S01-042.json`, and complete pre-compaction Markdown and scene snapshot were separately archived.

## Write and verify
Update `world_state.json` with the fetched blob SHA on `main`, then update `CURRENT_CAMPAIGN_STATE.md` with its fetched SHA and the **replacement compact snapshot**; re-fetch both and verify scene ID, actor, current time, exact resources and consistent situation. If one write fails, do not claim complete save; reconcile or provide a precise unsaved state block. Pure rule questions or audits without in-world advance normally need no live-state rewrite. When rules change permanently at the user's direction, update the relevant `01_RULES` / companion files; don't quietly edit historical events.

**Never:** invent a roll, append a full transcript to the hot handoff, heal wounds without earned care, spawn a missing NPC, treat an archive's pre-start conditions as live, invent an unobserved crime clue, resurrect a destroyed brain core, force Nell's choices, leak sealed origins, assume police intervene in a Phenom operation, or store API keys.
