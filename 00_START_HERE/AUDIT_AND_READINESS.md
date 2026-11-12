# v2 preflight audit and campaign readiness ledger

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
