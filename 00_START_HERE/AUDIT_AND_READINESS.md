# v2 preflight audit and campaign readiness ledger (HISTORICAL)

> **ARCHIVED PREFLIGHT BASELINE, NOT LIVE GAME STATUS.** Its older statements that no campaign has begun, no in-world time passed and 275 credits remain were true **before Session 1**, not now. The current campaign is ACTIVE. Read `09_STATE/CURRENT_CAMPAIGN_STATE.md` first and `09_STATE/world_state.json` for exact current numbers. Do not reset the campaign from this document. A new AI routing/index audit was completed after S01-047; archives are now under `09_STATE/ARCHIVE/`. The original preflight assertions below remain as historical records, not current instructions.

**Current canon (post-signoff):** Port Meridian, year 2189, eight districts, 88 fictional sites and 50 indexed authored cases. The PC is **Logan Brown**, all nine creation stages and Decisions 1–74 approved; Stage 9 case board SIGNED. Out-of-character D61 true origin SYNTHETIC (Logan still believes human), D73 original NOCTURNE-15 accompanied Logan at manufacture. Equipment accounting finalized with 275 credits unspent. The campaign remains NOT STARTED: no session, scene, roll or in-world timestamp has been advanced.

## Coverage checks

- [x] District IDs and location backlinks checked: CR/TI/SC/LM/GR/HS/AS/BW, each 11 locations.
- [x] All 50 case documents exist, link to valid districts and other dossiers, and have three independent initial clues and two authored pressure-conflict combat opportunities.
- [x] Each case has an added local-material cause, secondary personal interests, tactical countdown, subjective synthetic life moment and explicit aftereffects; not every case is a synthetic victim morality play.
- [x] Scene escalations reconciled against the canonical encounter places in each case so the Keeper doesn't teleport combat to an incompatible district.
- [x] Real machine personhood grows through memory, experience, consent, conflict, error and authorship, **not** a signal, universal program, item reward, point track or manufactured moral monologue. A synthetic may hurt others and remain morally responsible.
- [x] The player's worldview isn't predetermined; the example of a synthetic maid and child is a storytelling benchmark, not a compulsory central plot or retconned reveal.
- [x] Combat is a **primary method of discovering truth**: every major fight has physical geography, mission stakes, witnesses or evidence at risk, and aftermath that is recorded in state. Avoid inevitable fights that negate investigation or force an ending.
- [x] Fixed 3d6 resolution and two actions, one reaction for every combatant; two equipped close techniques and two ranged techniques; no boss or implant exceptions.
- [x] Four grounded quality tiers for techniques, abilities and hardware. Nonlethal weapons still cause medical risks; synthetic and human wounds persist.
- [x] 28 ranged weapons, 47 firearm parts, 12 close weapons, 18 close parts, 24 cyberware variants and 32 field tools with tradeoffs, traceability and credit economy.
- [x] Twelve named local vehicles and ten grounded pursuit packages, aligned with the existing vehicle class HP, Protection and chase rules.
- [x] A playable pre-session budget, three optional legal builds, no forced PC backstory, and a seeded public opening, a tactical starter scene and a case/clock state tracker.
- [x] Player case board separated from 50 confidential Keeper dossiers; opening narration does not reveal the answer to a case.
- [x] Legacy generators isolated so rerunning them cannot accidentally discard canonical revisions.
- [x] All text data stored in deterministic Markdown/JSON; pure-stdlib Python validity checks and quick lookup.

## The actual starting gate

The **source campaign is playable in chat or at a tabletop**, not a deployed application and not an autonomous always-on simulation. **Logan's character creation is already complete and approved.** Do NOT ask him to recreate name, skills, equipment, origins or the case board. The ONLY remaining gate to the first scene is a **separate explicit player command to start the campaign**. New PCs may use the optional generic creation templates individually. The Keeper must never invent prior rolls or game events.

**One canonical source per concern:** skill/rule interpretations `01_RULES`; concrete locations `locations.json` and district pages; definitive case truth `07_CASES/keeper/CASE_XX`; public leads `CASE_BOARD_PLAYER.md`; ongoing outcomes `09_STATE`. Narrative expansions modify the case rather than supersede the first half without notice. For a specific combat, check its active dossier plus `08_KEEPER/SCENE_PACK_01_HARBOR_NINE.md` only if running the starter scene. The opening case is optional.

## Readiness and continuity audit note

The core indexing/structural checks are part of the audit. At runtime always consult the signed `09_STATE` files rather than old generic template instructions, and use the current `10_TOOLS/validate.py`/`smoke_test.py` commands for local verification. Do not claim these scripts were executed remotely merely because their conditions were independently checked. Live state changes during play; update the permanent character ledger only at session end if lasting facts change.

## Preflight command

From repository root:

```bash
python 10_TOOLS/validate.py
python 10_TOOLS/smoke_test.py
```

A passing test verifies structural continuity and several defined mechanics. Human Keeper judgment is still necessary for portrayal, tactics, NPC motives, pacing, and making credible calls when new player choices introduce events that can't be prewritten. Do not falsely claim the tests simulated all 50 investigations or proved every possible future interaction.

## November 2026 signed-character repository audit

**Scope:** Inspected the complete `main` tree of **121 tracked files**, including all 50 Keeper case dossiers, all JSON data catalogs, game and world rules, generic player resources, Keeper modules, state/character records, official equipment reference, tests and clearly archived one-time generators. This is a source/structure/continuity review, **not** a simulation of future live gameplay.

**Source/data checks with no observed failures:** 8 districts × 11 keyed locations = **88**; **50** numbered case records and **50** complete case dossiers; **28** ranged weapon frames, **47** firearm attachments, **12** melee frames, **18** close weapon mods, **24** cyberware entries and **32** field tools. Case indexes/locations use unique IDs, valid case links and valid place backlinks. Each of the 50 case dossiers retains its mandatory original and v2 case, moral choice, tactical escalation, mid-combat revelation, pressure and aftermath sections. All **183** explicitly linked `CASE_*.md` cross-file references checked exist. Root README relative links resolve (including the districts directory).

**Character checks with no observed failures:** Logan's creation is approved through Decision 74, case board signed, true D61 synthetic origin and knowledge split preserved, D73 original NOCTURNE-15 manufacture-time possession fixed without invented manufacturer/GHOST tie, D74 note not an active case, 2 actions/1 reaction, 2 Close/2 Ranged Standard techniques, 2 Standard noncombat abilities, 22/22 trained skill ranks, 2/4 EX GHOST palmar slots, Twin-Strike's extra half-normal damage alongside a full equipped technique (+1 Strain, actual cartridge), Split-Frame same-action TN14 throw, one NOCTURNE-15 at damage 4/+1 accuracy, 15 loaded +45 spare rounds, six inventory entries, **4,225 allocated / 275 unspent**, no started scene, cases or in-world time.

**Reconciled readiness issues:** Obsolete unassigned-PC instructions were clearly marked as templates, signed-character and separate start gates were fixed, Johns's later customization vs. true original NOCTURNE-15 provenance was aligned across weapons and NPC files, an unearned opening-scene debt cue was removed, GHOST's leftover `mechanically_enabled_for_play=false` flag from incomplete character creation was set ready without triggering play, stale Stage 9 and save-policy language was corrected, the cyberware reference was updated to final state, and validator/smoke-test source added signed-creation checks. **Save policy:** live world/handoff for meaningful gameplay changes; permanent Logan character ledger only at session end for truly lasting changes or upon explicit player request.

**Verification limitation:** The source files were fetched and structurally checked using the connected GitHub integration, but a local clone was not available in this environment. The Python commands below were **not executed here**; do not claim their PASS output without running them in a working checkout. The enhanced validator distinguishes pre-start invariants from legitimate in-play changes so an activated case or spent ammunition will not falsely invalidate the repository after the campaign begins.

**Readiness result:** The source and state are coherent for the next separately authorized game session, subject to the normal runtime tests and on-the-fly fair Keeper adjudication. No campaign scene, roll or time was advanced by the audit.
