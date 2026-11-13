# 3d6 core rules — Port Meridian, version 2.0

## Player-controlled dice — binding table rule (Session 1)
**The player supplies every new physical 3d6 result.** The Keeper must never generate, simulate, invent, randomly sample, or quietly choose die faces for Logan, Anna, NPCs, opponents, environmental checks or procedural tables. Instead state the exact check/actor, three clickable D6 inputs, attribute + skill + modifiers, target and stakes, then WAIT for the player's three selected die faces. Previously resolved historical rolls remain recorded, but an assistant-made roll for a check still **pending** resolution is voided and rerolled by the player. The player may submit a freeform action without dice; adjudicate it without a roll when no stakes exist, otherwise request the missing dice. The standard after-roll, before-consequences Push choice remains entirely the player's. The always-on player companion at the bottom of each Keeper reply is defined by `08_KEEPER/LIVE_COMPANION_TRACKER.md` and `LIVE_COMPANION_CONFIG.json`.

## Resolution
## Player-approved Logan one-roll-per-turn Attack rule (S01-047)

Logan supplies **ONE 3d6 triplet for ALL of his own legal paid Attack actions within a combat turn**. The first triplet used for a legal attack is retained and its same natural faces/sum are reused for the second paid Attack in that turn, whether melee, ranged, or different equipped techniques. Calculate EACH attack separately using its correct attribute, skill, weapon accuracy, technique, range, wounds, target/cover/Defense, defender reactions and the immutable **-2 to the second Attack action**. A defender may use a pre-roll-eligible reaction against each attack if still ready; it does not gain bonus reactions. Do not ask Logan for a second attack roll merely because his second attack uses a different technique. Each new Logan turn starts fresh: no carryover.

**Natural18 critical and matching-pair/triple GHOST trigger separately for each SUCCESSFUL, physically legal Attack that reuses those same faces.** Each Attack applies its own critical damage or eligible alternative and its own one automatic GHOST follow-up (if operational and physically possible), its own armor and wear, separate ammo (including extra GHOST shot) and +1 Strain per executed GHOST follow-up. Multiple eligible attacks in a turn may legitimately produce multiple GHOST follow-ups, but these never add paid actions or reactions, and normal action/target caps apply. A failed/invalid attack does not earn a critical or GHOST hit, no matter what the dice were. No attacker roll is reused for a separate NPC physical defense/resistance to Split-Frame, or a Logan non-Attack check (Grapple defense, Escape, hazards, initiative); those need independent actual rolls by their rightful roller. NPC attacks remain independent unless player explicitly changes their rules. User's separate permission for Keeper to roll Phenom NPC dice remains scoped to the present encounter. Free normal movement and two paid actions/one reaction unchanged. This instruction overrides older wording requiring a new Logan 3d6 roll for every separate Attack.


Roll **3d6 + Attribute + trained Skill + situational modifiers**. Meet or beat the target number. The roll is made in the open unless it would disclose a secret fact; for hidden checks, the Keeper should declare stakes first and use a verifiable roll log. Do not change a roll after seeing it. No exploding dice.

**Target numbers:** 8 routine under pressure, 10 easy, 12 standard, 14 difficult, 16 severe, 18 exceptional, 20 near-impossible. Trivial things with no stakes do not require rolls. If access or knowledge is completely impossible, the Keeper says so before rolling rather than calling for TN 30.

**Attributes (0–3 at creation, possible 4 at advanced play):** Might (force), Agility (coordination), Endurance (physical resistance), Perception (senses), Logic (analysis), Nerve (composure and resolve), Presence (social influence). A score 0 is ordinary untrained, 1 good, 2 exceptional practice, 3 elite and 4 maximum with major earned advancement. Attribute 4 is possible for a synthetic specialty or focused enhancement but must stay within grounded physical limits. An implant never makes someone omniscient.

**Skills (0–4 trained ranks):** Athletics, Brawling, Blades, Sidearms, Longarms, Heavy Weapons, Evasion, Stealth, Investigation, Forensics, Medicine, Engineering, Electronics, Intrusion, Vehicles, Streetwise, Empathy, Persuasion, Intimidation, Deception, Bureaucracy, Survival, Command. Rank 0 untrained, 1 practiced, 2 professional, 3 expert, 4 master. To attempt advanced professional tasks like neurosurgery or deep memory forensics, a relevant rank 2 and appropriate tools are required even when the TN is easy; allies and licenses can substitute.

**Opposed checks:** both roll, higher total wins; ties favor the defender/status quo. In combat, attacks instead use static Defense to avoid doubling resolution time. A social success never removes informed consent or directly controls a PC.

**Doubles, triples and extreme outcomes:** Natural 18 grants a critical success if the action was feasible: +2 weapon damage OR a non-damage benefit such as bypassing one point of cover, a fast evidence capture, or an ally’s safe extraction. Natural 3 causes a complication in addition to failure when real stakes exist, not an automatic weapon explosion or arbitrary death. A margin of 5+ on any check yields a *strong success* granting one small relevant edge. These effects are not extra actions. Natural 18 cannot hit an out-of-range target or breach an impossible physical barrier. A roll is not an oracle about someone’s legal identity.

**Situational modifiers:** substantial preparation or tactical edge +2; extreme obscuration, poor light without suitable optics, unstable vehicle or injury -2; modest advantages generally +1. The **net situational modifier is capped at +3/-3** excluding armor defense, cover and wounds, preventing attachment stacking. Help: one ally spends an action and makes a relevant TN12 check to grant +2 to the lead actor’s next check; failure exposes helper to the same consequence but does not deny the clue. Multiple helpers do not stack.

**Quality tiers:** Lower Quality, Standard, Rare, Exquisite. Item quality changes reliability, options, specific capabilities and costs, not the number of actions or the universal dice roll. Skill *training ranks* remain separate from quality-tier **techniques** and gear. See `QUALITY_TIERS_AND_TECHNIQUES.md`.

## Remote evidence service timing (Anna)
The player-approved contact Anna may dispatch lawful casework through the existing wrist console while Logan performs other actions. Its **natural 3d6 dispatch table is a specific service timer**, not Logan's Attribute + Skill check, not a combat action, not eligible for Stress push and not a substitute for investigative evidence access. See `01_RULES/ANNA_REMOTE_CASEWORK.md` and its machine-readable `.json` table. Official-request turns are 5 minutes each; pre-authorized field-packet turns are 6-second rounds. Ordinary checks and two-actions/one-reaction economy remain unchanged.

## Resources
- **Health:** 12 + 2×Endurance; player example Endurance 2 has 16 HP.
- **Guard:** 3 + Agility + Evasion ranks, max 10. Spend no Guard passively; it acts as the source for some reactive techniques and physical grit.
- **Stress:** 0–6. At 3+ Stress, Nerve/Empathy checks take -1; at 6 Stress the character is Shaken (-2 to offensive rolls) until safe recovery. Stress never forces a PC to take an action they did not choose.
- **Strain:** 0–6 from cyberware overuse and emergency medical work. At 4+ Strain, implant-based checks -2; at 6 Strain, active cyberware powers stop and require cooling or maintenance. Passive vital organs still work. The limit is a technical safety margin, not sanity loss.
- **Evidence:** case records tagged Verified, Corroborated, Disputed, Contaminated or Rumor. Evidence is not a generic pool of clues to buy solutions.
- **Heat:** 0–6 per district, based on **observed** or traceable misconduct. Heat 0 quiet, 2 noticed, 4 wanted locally, 6 active manhunt. Heat never rises just because the Keeper wants an ambush.

## Push yourself
After seeing the rolled total but before the consequences are applied, take **1 Stress** to gain +2 on that check, once per check. This cannot create a natural critical, exceed the situational cap from other modifiers, bypass prerequisites, or resurrect burned evidence. Combat skill use may separately create Strain as specified.

## Threat tiers and fairness
Tier 1 street threat, Tier 2 professional, Tier 3 armored/elite, Tier 4 strategic operation. Tiers calibrate enemy pools, ammunition, armor and tactics; they never give an enemy a third action. A Tier 4 mission should be survivable via allies, information, and noncombat objectives; otherwise telegraph that an unprepared frontal attack is suicidal.

## Resolution example
A detective with Perception 2 and Investigation 2 searches a wet cargo lock at TN14; 3d6 result 9 gives total 13. The scene yields the **core clue** because it is essential; the failure means a delay and an approaching contractor patrol, not that the investigator misses the only trace. If the detective pushes for +2 by accepting Stress, they obtain the print quickly and avoid the patrol. A combat roll is different: on a miss, the attack misses; no automatic damage.
