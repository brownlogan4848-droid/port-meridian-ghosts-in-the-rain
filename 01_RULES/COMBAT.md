# Tactical combat — two actions, one reaction, stories through violence

## Immutable action rule
**Every PC, enemy and allied combatant has exactly TWO actions on their own turn and ONE reaction between the start of one turn and their next turn.** No equipment, implant, elite trait, technique, boss phase, stimulant, morale bonus, haste power or surprise grants an additional action or reaction. Incapacitated characters cannot act. Extra attackers from a faction are separate bodies with their own turns, not bonus turns for a boss. Automatic turrets act on declared initiative as their own units; no secret off-turn free attacks.

## Round procedure
1. State objective and visible conditions (who is in danger; what evidence, escape route or machine matters).
2. Initiative: roll 3d6 + Agility + Perception (not a skill). Highest first, reroll ties between combatants if it matters, otherwise PCs win tie. Keep order until scene changes materially.
3. On turn: take any TWO actions in any order. A Free utterance is a few words, not a full argument, reload or complex command. You may forgo actions.
4. Between turns: one reaction, normally **Dodge, Brace, Parry or Suppress**, only where eligible. It refreshes at start of the character's own turn.
5. At end of round: advance public scene clock, smoke, fire, flooding, moving vehicle or evidence destruction **once**. Telegraph environmental damage one round ahead unless surprise is justified by established fiction.
6. End immediately if attackers retreat/surrender and their objective no longer contests the scene. Don't force cleanup slaughter.

## Actions (each costs one)
**Move:** up to 6 m on safe ground; up to 3 m while crawling/climbing/running through difficult terrain. **Sprint:** 10 m, no attack bonus and counts as moving; cannot cross impassable obstacles. **Attack:** one weapon attack or one equipped combat/ranged technique replacing that attack. **Aim:** +2 on the next ranged Attack this turn against one visible target; lost if the shooter moves or suffers damage before that shot. **Reload:** one magazine/cell; weapons with slow reload specify two sequential Reload actions. **Draw/Swap:** ready a weapon/item. **Interact:** open a panel, haul a witness 3 m, disarm a simple alarm, secure a recorder, apply tourniquet, change a switch. **Help:** grant an ally the core rules' check bonus. **Grapple/Shove:** contested physical check. **Stabilize:** Medicine TN12, stopping Bleed or preventing a dying character from deteriorating; injured person remains down. **Hack:** Electronics or Intrusion check against a stated local device. **Guard:** establish a 3 m zone: reaction may be used to make a normal attack at -2 when a hostile crosses it, once. **Recover:** reduce Stress by 1 if behind cover and not threatened, or clear 1 Strain using a cold pack or safe power-down. **Disengage:** move 3 m out of melee without free strikes (there are no automatic opportunity attacks otherwise).

**Repeated attack:** A character may Attack twice with their two actions; the second Attack in a turn is -2 to hit, regardless of weapon hand or technique. No dual wield or recoil accessory cancels that penalty, though Aim can offset it only if separately purchased with an action and cannot coexist with two attacks in the same turn. Attacks do not create free moves.

## Hit, damage, defense
Ranged Attack: `3d6 + Agility + Sidearms/Longarms/Heavy Weapons` vs **Defense = 11 + Agility + Evasion**. Melee Attack: `3d6 + Might + Brawling/Blades` vs Defense. Weapon accuracy modifier (if any) enters the net situational cap. A target out of line-of-sight cannot be shot unless the specific weapon permits penetrating visible light cover. At point-blank (0–2 m), rifles and heavy guns suffer -2 unless a folding-stock or close-retention mod applies; sidearms do not. Outside a weapon's effective range, -2; beyond its listed maximum range, no attack.

Weapon lists base **Damage**; on hit subtract armor **Protection** (normally 0–3), then lose HP, minimum **1** if a physical strike penetrates; high-grade sealed armor can prevent damage entirely if the weapon is rated unable to penetrate it. Cover does not reduce damage: **light cover +2 Defense, heavy cover +4 Defense**; if cover is destructible track its integrity, e.g., 6 HP light or 12 HP heavy. Leaning from cover costs no action when attacking from the same spot. Suppression attacks are against a zone, not an invisible enemy; use technique definitions.

**Wound thresholds:** When a single hit inflicts 5+ HP *after armor*, suffer a wound: -1 to physical checks until treated; at 9+ take a severe wound: -2 to physical checks, reduced Move 3 m and Bleed. One character can hold two minor wounds before the third becomes severe. Treatment with Medicine TN12 and supplies converts Bleed to stabilized; proper care over 24–72h removes penalties. Severe wounds require surgery or equivalent technical repair. Physical trauma to synthetics and humans has different materials, not different moral value. A combatant at 0 HP is **Down**, no actions/reaction, and begins a three-round death/irreversible core-failure clock unless stabilized; attacks on downed people are intentional violence with legal and faction consequences. The Keeper should not casually execute downed PCs in cutscenes.

**Armor options:** conceal vest P1, tactical vest P2, full response suit P3; heavier armor imposes -1 Stealth/Agility checks where applicable. Armor wear on critical penetrating hits: reduce its Protection by 1 until repaired. No cyberware + armor combination can exceed 4 Protection without specifically telegraphed specialized anti-vehicle technology (not ordinary personal kit).

## Reactions, one per round
- **Dodge:** if not restrained or pinned, add +2 Defense vs one incoming attack; may shift 1 m only if safe open space exists. Must declare before attacker rolls.
- **Brace:** vs a visible attack, add +2 armor Protection against that one hit but forfeit any Guard reaction currently set. Must declare before hit is resolved.
- **Parry:** with melee weapon or trained Brawling within 2 m, +2 Defense against one melee attack, declare before roll.
- **Guard attack:** if Guard action was taken, reaction to fire at crossing hostile -2; if used, no Dodge/Brace that round.

## Grapple, disabling and nonlethal
Grapple: melee opposed `3d6 + Might + Brawling` vs target `3d6 + Might or Agility + Brawling or Evasion`, defender chooses attribute/skill pairing. Winning establishes **Held**, preventing Move until target wins an Escape action check or grapple breaks. Held gives attackers +2 to melee attempts (still under situational cap), does not cause automatic hits. A stun or baton attack may declare nonlethal before the roll: on 0 HP target is incapacitated rather than dying if that type of damage plausibly works on target; attackers can still inflict lasting injury. High-voltage gear is dangerous to human hearts and synthetic cores; never treat it as guaranteed harmless.

## Ranged fire, ammo and reload
Each weapon has a capacity and an ammo expenditure per Attack (normally 1; burst 3). A magazine is a tracked item. Burst is an attack with +1 Damage and -1 accuracy, never extra attacks. Sustained fire is a specific suppressing technique. Ammunition is visible and counts toward aftermath cost. Silencers reduce audible range but do not make gunshots imperceptible or erase forensic marks.

## Combat skill loadouts
Every participant chooses **up to two CLOSE-COMBAT TECHNIQUES and up to two RANGED TECHNIQUES** before entering danger. They are not the general Brawling/Sidearms/etc trained skills. See `QUALITY_TIERS_AND_TECHNIQUES.md` and its additional **20-technique** companion `GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md`. Equipped techniques replace an Attack or other specified action and never grant bonus actions. Any new technique must have a tier, clear trigger, cost, contest, effect, counterplay and explicit cap. AI enemies obey the same loadout constraint, including bosses.

**Gun-fu execution and implant compatibility:** Throws, point-blank shot-to-throw combinations, cover slides, parry counters and firearm transitions use the **same two actions, one reaction, 3d6, ammo, range and armor rules**. The new catalog provides explicit effects, prerequisites, defensive options and quality tiers. **One attack-linked technique or GHOST Reflex Twin-Strike**, never both; on a legal, operational matched-pair hit the automatic GHOST signature resolves with its original reduced follow-up and +1 Strain instead of a declared incompatible technique rider, as detailed in the companion. No independent free Move, full throw-and-shoot in one action, extra target or unearned disarm is allowed.

## Scene clock and tactical stakes
Use a visible 4- or 6-step **scene clock** separate from each case's slower pressure clock. An example: 0/4 records secure; 1/4 guard prepares incendiary charge; 2/4 smoke starts; 3/4 files threatened; 4/4 backup burned. Players can spend Interact/Hack/Move actions to beat it. If the record burns, other leads still exist. Every fight should have two of: protect someone, capture a living suspect, keep an exit open, intercept a transport, preserve evidence, prevent infrastructure loss, negotiate surrender, fight a holding action, or pursue someone without harming civilians. Killing all enemies is a possible tactic, not the required victory condition.

## Encounter math and solo detective scaling
One competent PC: 1 equal-tier adversary or 2 weaker antagonists as a normal hard fight; 3 or more armed foes are lethal unless player has terrain, ambush, allies, or an escape objective. For each extra PC, add one comparable foe OR one meaningful time-sensitive objective, not both. Dangerous bosses have armor, trained defense, special terrain and allies but exactly two actions and one reaction. Avoid ambushes whose only winning path is a dice miracle. Telegraphed lethal threats can be withdrawn from.

## Example round
The detective (AGI2, Sidearms2) has 16 HP and faces a response guard (Defense 14, P1). The detective spends action 1 to Move behind a thick maintenance cart and action 2 to shoot. The 3d6 result 11 + 2 + 2 = 15, a hit. Sidearm base damage 5; P1 reduces to 4, guard loses 4 HP. The guard uses its reaction to Brace *before the attack roll* if declared, gaining +2 P and reducing damage to 2 instead. On its own turn the guard spends one action to Reload and one to fire. The encounter clock then advances. The detective cannot retroactively fire twice or receive a bonus action from an implant.

For close weapon frames and customization, see `04_EQUIPMENT/MELEE_AND_CAPTURE_MODS.md`. Quality and mod-slot restrictions apply just as they do to ranged chassis.
