# 1.1 Core 3d6 Rules

> **Part 1 · Rules of Play** · Chapter 1.1 · `01_RULES/01_CORE_3D6.md` · Contents: `RULEBOOK.md`
>
> **Use it for:** checks and TNs, Push, natural 3 and 18, health, wounds, Stress and Strain.
>
> **See also:** 1.2 Combat (`01_RULES/02_COMBAT.md`) · 1.6 Quality Tiers and Techniques (`01_RULES/06_QUALITY_TIERS_AND_TECHNIQUES.md`)

## 1.1.1 Player-controlled dice — binding table rule (Session 1)
**Default:** The player supplies actual 3d6 for all combatants and checks. **Explicit current exception:** for the active Phenom PH01–PH04 encounter, the player authorized Keeper-run independent unbiased secure NPC 3d6 (actual faces and modifiers logged). This exception does NOT apply to Logan: **the player always supplies Logan's own dice**. Logan's **first Attack triplet is reused for both of his legal paid Attack actions during the SAME turn** with separate modifiers and the second-Attack −2, as detailed below. All non-Attack checks still require an independent physical roll by the rightful roller. For any roll not covered by express exception, state the check/actor, three D6 inputs, modifiers, target and stakes, then WAIT for the player's real faces. Previously resolved historical rolls remain recorded, but an assistant-made roll for a check still **pending** resolution is voided and rerolled by the player. The player may submit a freeform action without dice; adjudicate it without a roll when no stakes exist, otherwise request the missing dice. The standard after-roll, before-consequences Push choice remains entirely the player's. The always-on player companion at the bottom of each Keeper reply is defined by `08_KEEPER/06_LIVE_COMPANION_TRACKER.md` and `LIVE_COMPANION_CONFIG.json`.

## 1.1.2 Logan's one-roll-per-turn Attack rule

Defined in full in `01_RULES/02_COMBAT.md`: one player-supplied 3d6 triplet covers all of Logan's legal paid Attacks in a turn, the second Attack takes −2, and critical and GHOST are checked separately for each successful Attack. Other checks always need their own dice.

## 1.1.3 Resolution

Roll **3d6 + Attribute + trained Skill + situational modifiers**. Meet or beat the target number. The roll is made in the open unless it would disclose a secret fact; for hidden checks, the Keeper should declare stakes first and use a verifiable roll log. Do not change a roll after seeing it. No exploding dice.

**Target numbers:** 8 routine under pressure, 10 easy, 12 standard, 14 difficult, 16 severe, 18 exceptional, 20 near-impossible. Trivial things with no stakes do not require rolls. If access or knowledge is completely impossible, the Keeper says so before rolling rather than calling for TN 30.

**Attributes (0–3 at creation, possible 4 at advanced play):** Might (force), Agility (coordination), Endurance (physical resistance), Perception (senses), Logic (analysis), Nerve (composure and resolve), Presence (social influence). A score 0 is ordinary untrained, 1 good, 2 exceptional practice, 3 elite and 4 maximum with major earned advancement. Attribute 4 is possible for a synthetic specialty or focused enhancement but must stay within grounded physical limits. An implant never makes someone omniscient.

**Skills (0–4 trained ranks):** Athletics, Brawling, Blades, Sidearms, Longarms, Heavy Weapons, Evasion, Stealth, Investigation, Forensics, Medicine, Engineering, Electronics, Intrusion, Vehicles, Streetwise, Empathy, Persuasion, Intimidation, Deception, Bureaucracy, Survival, Command. Rank 0 untrained, 1 practiced, 2 professional, 3 expert, 4 master. To attempt advanced professional tasks like neurosurgery or deep memory forensics, a relevant rank 2 and appropriate tools are required even when the TN is easy; allies and licenses can substitute.

**Opposed checks:** both roll, higher total wins; ties favor the defender/status quo. In combat, attacks instead use static Defense to avoid doubling resolution time. A social success never removes informed consent or directly controls a PC.

**Doubles, triples and extreme outcomes:** Natural 18 grants a critical success if the action was feasible: +2 weapon damage OR a non-damage benefit such as bypassing one point of cover, a fast evidence capture, or an ally’s safe extraction. Natural 3 causes a complication in addition to failure when real stakes exist, not an automatic weapon explosion or arbitrary death. A margin of 5+ on any check yields a *strong success* granting one small relevant edge. These effects are not extra actions. Natural 18 cannot hit an out-of-range target or breach an impossible physical barrier. A roll is not an oracle about someone’s legal identity.

**Situational modifiers:** substantial preparation or tactical edge +2; extreme obscuration, poor light without suitable optics, unstable vehicle or injury -2; modest advantages generally +1. The **net situational modifier is capped at +3/-3** excluding armor defense, cover and wounds, preventing attachment stacking. Help: one ally spends an action and makes a relevant TN12 check to grant +2 to the lead actor’s next check; failure exposes helper to the same consequence but does not deny the clue. Multiple helpers do not stack.

**Quality tiers:** Lower Quality, Standard, Rare, Exquisite. Item quality changes reliability, options, specific capabilities and costs, not the number of actions or the universal dice roll. Skill *training ranks* remain separate from quality-tier **techniques** and gear. See `06_QUALITY_TIERS_AND_TECHNIQUES.md`.

## 1.1.4 Remote evidence service timing (Anna)
The player-approved contact Anna may dispatch lawful casework through the existing wrist console while Logan performs other actions. Its **natural 3d6 dispatch table is a specific service timer**, not Logan's Attribute + Skill check, not a combat action, not eligible for Stress push and not a substitute for investigative evidence access. See `01_RULES/10_ANNA_REMOTE_CASEWORK.md` and its machine-readable `.json` table. Official-request turns are 5 minutes each; pre-authorized field-packet turns are 6-second rounds. Ordinary checks and two-actions/one-reaction economy remain unchanged.

## 1.1.5 Resources
- **Health:** 12 + 2×Endurance; player example Endurance 2 has 16 HP.
- **Guard:** 3 + Agility + Evasion ranks, max 10. Spend no Guard passively; it acts as the source for some reactive techniques and physical grit.
- **Stress:** 0–6. At 3+ Stress, Nerve/Empathy checks take -1; at 6 Stress the character is Shaken (-2 to offensive rolls) until safe recovery. Stress never forces a PC to take an action they did not choose.
- **Strain:** 0–6 from cyberware overuse and emergency medical work. At 4+ Strain, implant-based checks -2; at 6 Strain, active cyberware powers stop and require cooling or maintenance. Passive vital organs still work. The limit is a technical safety margin, not sanity loss.
- **Evidence:** case records tagged Verified, Corroborated, Disputed, Contaminated or Rumor. Evidence is not a generic pool of clues to buy solutions.
- **Heat:** 0–6 per district, based on **observed** or traceable misconduct. Heat 0 quiet, 2 noticed, 4 wanted locally, 6 active manhunt. Heat never rises just because the Keeper wants an ambush.

## 1.1.6 Push yourself
After seeing the rolled total but before the consequences are applied, take **1 Stress** to gain +2 on that check, once per check. This cannot create a natural critical, exceed the situational cap from other modifiers, bypass prerequisites, or resurrect burned evidence. Combat skill use may separately create Strain as specified.

## 1.1.7 Threat tiers and fairness
Tier 1 street threat, Tier 2 professional, Tier 3 armored/elite, Tier 4 strategic operation. Tiers calibrate enemy pools, ammunition, armor and tactics; they never give an enemy a third action. A Tier 4 mission should be survivable via allies, information, and noncombat objectives; otherwise telegraph that an unprepared frontal attack is suicidal.

## 1.1.8 Resolution example
A detective with Perception 2 and Investigation 2 searches a wet cargo lock at TN14; 3d6 result 9 gives total 13. The scene yields the **core clue** because it is essential; the failure means a delay and an approaching contractor patrol, not that the investigator misses the only trace. If the detective pushes for +2 by accepting Stress, they obtain the print quickly and avoid the patrol. A combat roll is different: on a miss, the attack misses; no automatic damage.
