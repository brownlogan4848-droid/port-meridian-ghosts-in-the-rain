# Port Meridian — Combat Fastflow v3 / Keeper Quick Card

**FIRST for each fight.** Full authority, exceptions and scenario tests: [`COMBAT_FASTFLOW_V3.md`](COMBAT_FASTFLOW_V3.md). Live stats and scene: **`09_STATE/CURRENT_CAMPAIGN_STATE.md` plus this chat's resolved actions**, NOT the frozen historical `world_state.json`. Combat is a dramatic engine for investigation, not a series of abstract hit points. **Use from S1 Round7 onward; don't retcon past turns.**

## Screen 1: what Logan can see

1. **Goal** (why enemies are here, what can be protected/lost), and **one actual clock trigger**.
2. **Named battlefield zones** connected by `OPEN / DOOR / DIFFICULT / VERTICAL / BLOCKED`. State real cover, hazardous surface, and an exit.
3. **Relative range to each relevant actor:** **Engaged** hand-to-hand; **Close** nearby/one safe step; **Medium** across area/two–three links; **Far** long lane/four+ links. Range does **not** grant LOS. Use `CLEAR / LIGHT cover +2 Defense / HEAVY +4 Defense / BLOCKED`.
4. **What the enemy wants**, not just where its gun points; civilian or evidence at risk. NPCs decide their own legal turns.

## Screen 2: turns, movement, reaction

- **Each actor:** **2 paid actions**, **1 reaction**, **1 free normal movement allowance**. Free step usually **one connected zone**; old physical caps **6m safe / 3m difficult** still bind. Split positioning around actions, not a fresh move after each action.
- **Sprint** costs 1 paid action: typically at most **2 total compatible steps, up to 10m TOTAL** this turn counting free movement, **−1 later Attack**. **Disengage** paid, avoids prepared Guard crossing, adds only physically valid old 3m separation. Door opening, reload, vehicle summon and Stand from Grounded = paid **Interact**.
- **Paid actions:** Attack/technique, Sprint, Aim+2 (lost on movement/damage), Reload, Draw/Swap, Interact/Stand, Guard, Help, Grapple/Shove, Stabilize, Hack, Recover, Disengage, meaningful social offer.
- **Reaction declared BEFORE incoming roll:** Dodge **+2 Defense**, Brace **+2 Protection on one hit**, melee Parry **+2 Defense**, or prepared Guard's **one −2 reaction shot** on a real narrow crossing. Spent until start of defender's next turn; no stack or free opportunity attack.

## Screen 3: resolve ONE Attack cleanly

1. **Legal?** Correct held weapon/loaded ammo/technique/reach + real visible shot lane + reachable target + action slot. If invalid, **don't spend** attempted action/ammo.
2. Defender's eligible **pre-roll reaction**, if ready.
3. `3d6 + Attribute + Skill + accuracy + technique + circumstance/wound −2 second paid Attack (and −1 if Sprint before shot)` vs `Defense11 + Agility + Evasion + actual cover + active Dodge/Parry`. At Engaged, long rifle/heavy normally −2. Outside weapon **effective** but within listed **maximum** −2; beyond maximum illegal. Natural3 complication; successful natural18 critical +2 primary raw/allowed alternate.
4. **HP per hit:** `primary base raw + legal bonuses/crit − actual P (including Brace)`; wound on **one** postarmor hit **5+ minor / 9+ severe**; penetrating critical wears Protection −1 after packet. At 0HP Down, real 3-round deterioration until stabilization.
5. **GHOST** if successful paid Attack has matching natural dice and operational implant: **one physical extra half-normal-base-raw hit**, separate armor/ammo +1 Strain; may miss legal different target using original total. Repeat *independently per successful paid Attack* and **never as a third action**. Strain4–5 only implant-check −2; at6 shuts down **after action**.
6. Log ammo/Strain/wounds, who saw what, recoverable evidence and NPC intent. Advance clocks only on their actual trigger.

**Player dice:** Logan gives **one actual 3d6 triplet for ALL legal paid Attacks that turn**. First Attack and second Attack reuse identical faces, reapply **−2 second Attack**, calculate each target/reaction separately; independent GHOST and crit. New turn or separate nonattack check requires new faces. **Do not roll for Logan/Anna.** PH01–04 *this encounter only* Keeper NPC rolls explicitly authorized; other NPCs (including Nell) player-owned until changed. After an eligible rolled result, offer **Push +2 for +1 Stress once** before consequences.

## Technique shorthand — Logan's equipped four

| Technique | One-line rule |
|---|---|
| **Duster-Line Wall Glide** | Engaged melee Attack; on hit **−1 raw**, local shift into actual immediately adjacent cover. |
| **Turnstile Leg Reap** | Engaged melee Attack; forfeit raw damage to choose **physical placement including real shafts/hazards** on hit; hazard resolves normally. Player-approved exact Standard text controls. |
| **Two-Silhouette Sweep** | Two visible legal targets in **one tight cluster**; one Attack with **−2 technique** against both Defenses; 2 rounds, −1 raw each; second paid Attack −2 separately. No third GHOST target. |
| **Split-Frame Shot-to-Throw** | Engaged, pistol/free hand/balance. Hit gives pistol **−1 raw** and **independent defender TN14** physical resistance; failure Grounded on nearby clear floor. Matching successful dice may add GHOST with bullet/Strain. |

**Other conditions:** Held blocks movement until paid Escape; Grounded can feasibly act but paid **Stand/Interact** before Sprint, crawl short difficult free step; Off-Balance −1 next Attack. Throws/shoves of only 1–3m are *local*, never a free full-zone move. A specifically named Guard covers a **narrow threshold**, not a 360° circle.

**Different progress ladder:** Pursuit `Contact / Near / Far / Escaping / Gone` is **chase lead**, not Engaged/Close/Medium/Far shooting distance. The NIGHTSHADE-9 road summon is always available: paid Interact plus a fresh player routing roll (3d6+5 console, or 3d6+4 service routes with Street Index +2) vs route TN12/14/16; the result scales the Keeper-set base ETA (×½ / ×1 / ×1.5 / ×2). Real travel, no instant arrival or flying car. Full table: `04_EQUIPMENT/LOGAN_NIGHTSHADE_9_SIGNATURE_VEHICLE.md`.

## Screen 4: ending and player handoff

Narrate injury, surrender, escape, witness safety, physical clue opportunity and downstream faction effect. Report a **compact, true live HUD**: Logan `HP/Def/P/Guard/wounds | Stress/Strain | NOCTURNE loaded+spares | credits | named zone / enemy band / LOS | action slots / free step / reaction | clocks`. Show fresh three unselected D6 pickers **only if a new player-owned roll is required**; conditional action and target selectors, four technique shortcuts, reaction, dialogue, Submit. **Stop for Logan's choice**; never fill in his words.

**Current checkpoint (no time advance):** R7 midturn, lower vehicle-service corridor with Nell. Freight gate/hauler **MEDIUM** ahead on genuine lane; PH01/02/04 **BLOCKED LOS**, PH03 Down0. Logan **HP11/16 / Def17 / Guard9 / P1 / minor rib−1 / Stress0/6 / Strain5/6 / pistol5/15+45 / credits263**; **2 paid actions, free move spent, Dodge ready**. NIGHTSHADE offsite, summon **not transmitted**. This paragraph is a **historical checkpoint example**; in later rounds always use current world state instead.
