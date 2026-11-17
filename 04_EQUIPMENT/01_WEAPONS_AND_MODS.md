# 4.1 Firearms and Mods

> **Part 4 · Equipment** · Chapter 4.1 · `04_EQUIPMENT/01_WEAPONS_AND_MODS.md` · Contents: `RULEBOOK.md`
>
> **Use it for:** the 28 firearm frames, 47 attachments and how weapons are built (data: `weapons.json`, `attachments.json`).
>
> **See also:** 1.6 Quality Tiers and Techniques (`01_RULES/06_QUALITY_TIERS_AND_TECHNIQUES.md`) · 4.5 NOCTURNE-15, Logan's Pistol (`04_EQUIPMENT/05_LOGAN_NOCTURNE_15_SIGNATURE_PISTOL.md`)

## 4.1.1 System limits
Weapons are advanced **ballistic** instruments, not magical rayguns. The chassis determines damage, rate, size, capacity and baseline range. Every frame has one of four conditions: pristine, maintained, worn (-1 to attacks after prolonged combat), or broken (requires repair). Lower Quality frames start worn and may jam on natural 3. Standard are maintained, Rare offer one specialized feature from a manufacturer and Exquisite allow one chosen signature upgrade that must be an attachment-like non-action benefit. **No tier provides extra actions.**

**Construction:** choose a base frame, choose its frame quality, then install slot-compatible parts from `attachments.json`. LQ frames 1 active attachment slot, Standard 2, Rare 3, Exquisite 4. A frame's `compatible_slots` lists slot TYPES, not how many times each slot can be filled. Only one part from each named slot; `internal` can be used on any Rare/Exquisite weapon if available. Remove incompatible mods when swapping frame. Two accessories with the same bonus do not stack; total weapon-borne to-hit modifier capped +2, damage boost capped +2, personal armor bypass capped 1, and net situational modifier from all sources capped ±3. Mods do not make an impossible range or shot possible. An Exquisite weapon is still physically identifiable and legally controlled.

**Costs:** frame table prices are Standard. LQ ×0.5, Rare ×2.5, Exquisite ×6. Parts add listed price. A used weapon's history, registered serial, ammo lot, maintenance and sale record all create evidence; illegal parts raise heat if noticed. Every player has to pay service and ammo costs after prolonged combat. Ammo magazine = 1/15 of Standard frame cost rounded to nearest 10 credits, minimum 50; specialized ammo replaces ordinary stock and costs extra. Gun safety: drawing a weapon in public has legal consequences even if nobody is hit.

**Attachments** can be installed in downtime with Engineering TN12; licensed service usually succeeds automatically for fee, illegal Rare/Exquisite work TN14/16. Failure costs parts or advances suspicion, not an arbitrary explosion. Repair and reload respect the two-action system.

## 4.1.2 Logan's one-of-one player-selected Exquisite specialist sidearm
`05_LOGAN_NOCTURNE_15_SIGNATURE_PISTOL.md` records the one-off existing pistol that accompanied Logan upon manufacture (D73 Keeper truth) and that Logan and Johns **later customized together**, NOT an original joint scratch build. The user explicitly locked **Exquisite quality, damage 4, accuracy +1, 15-round capacity**. It is **not** a ninth mass-market pistol and is not added to `weapons.json` as a publicly purchaseable standardized frame. Working name **NOCTURNE-15** and cosmetic grip details remain customizable; the user explicitly approved its special one-off 2,500-credit pre-campaign Shared Craftsmanship Investment in D51 and **four loaded standard magazines at 60 credits each in D52** (one inserted, three spares), **1,760 credits remaining at D52**, with later approved equipment purchases reducing unspent starting funds to **275 credits** at signoff. The 5,100+ ordinary EX market benchmark is a comparison, not a resale payout. No other gear, debt or obligation presumed. It provides no free GHOST proc, bullet, extra action or manufacturer-origin reveal.

## 4.1.3 28 standard-frame weapons

| ID | Weapon | Class | Damage | Accuracy | Effective/max m | Magazine | Reload actions | ST price | Role |
|---|---|---|---:|---:|---|---:|---:|---:|---|
| W01 | Kestrel 9 | Pistol | 4 | +0 | 20/50 | 15 | 1 | 850 | Reliable polymer service pistol; standard carry for investigators |
| W02 | Vanta 11 | Pistol | 5 | -1 | 18/40 | 10 | 1 | 1100 | Hard-hitting compact, demanding recoil |
| W03 | Civic 6 | Pistol | 3 | +1 | 16/35 | 18 | 1 | 750 | Light urban carry, easy to conceal |
| W04 | Ardent PX | Pistol | 5 | +0 | 25/55 | 12 | 1 | 1800 | Police preference with smart holster pairing |
| W05 | Lace MkII | Pistol | 4 | +1 | 22/45 | 10 | 1 | 2200 | Precision slide and measured trigger |
| W06 | Torrent 50 | Pistol | 7 | -2 | 15/30 | 6 | 1 | 2600 | Specialized hand cannon; heavy report |
| W07 | Mori Whisper | Pistol | 3 | +0 | 15/30 | 13 | 1 | 1200 | Compact subsonic specialist, low-flash |
| W08 | Ashline Service | Pistol | 4 | +0 | 20/40 | 8 | 1 | 400 | Surplus repairable sidearm; easy parts |
| W09 | Keel MP | SMG | 4 | +1 | 28/70 | 28 | 1 | 1700 | Short weapon with stable controllable pattern |
| W10 | Aster C9 | SMG | 5 | +0 | 32/75 | 25 | 1 | 2300 | Corporate compact automatic weapon |
| W11 | Pilgrim 22 | SMG | 4 | +0 | 25/60 | 32 | 1 | 1600 | Dock-carried folding stock |
| W12 | Liminal PDW | SMG | 5 | +1 | 35/90 | 24 | 1 | 3100 | Bodyguard longarm with short sightline |
| W13 | Tide 3 | SMG | 3 | +1 | 22/50 | 40 | 1 | 1300 | Low-pressure security pattern |
| W14 | Quoin 8 | SMG | 5 | -1 | 30/70 | 36 | 1 | 1900 | Rapid cycling but difficult maintenance |
| W15 | Northstar AR | Rifle | 6 | +0 | 90/220 | 30 | 1 | 3200 | Ordinary precision service rifle |
| W16 | Siltway M2 | Rifle | 5 | +1 | 80/180 | 30 | 1 | 2800 | Dock rescue patrol carbine |
| W17 | Morrow DMR | Rifle | 7 | -1 | 140/330 | 15 | 1 | 5100 | Semi-auto marksman platform |
| W18 | Harlow X4 | Rifle | 6 | +1 | 110/260 | 24 | 1 | 5900 | Precise rare receiver with heat needs |
| W19 | Dawn Scout | Rifle | 5 | +1 | 100/230 | 20 | 1 | 3500 | Lightweight folding reconnaissance rifle |
| W20 | Ridge Longline | Rifle | 8 | -2 | 200/500 | 8 | 2 | 6200 | Heavy precision rifle, slow reload |
| W21 | Skiff BR | Rifle | 7 | +0 | 110/280 | 20 | 1 | 4300 | Salt-resistant battle rifle |
| W22 | Blackbay 45 | Rifle | 6 | +0 | 80/200 | 36 | 1 | 3800 | Police contract weapon, easy tracing |
| W23 | Dockhammer 12 | Shotgun | 8 | -1 | 12/26 | 6 | 2 | 1400 | Tight shell spread, two action tube refill |
| W24 | Rainmaker 8 | Shotgun | 7 | +0 | 18/35 | 8 | 1 | 2600 | Magazine-fed tactical shotgun |
| W25 | Hushline 20 | Shotgun | 6 | +1 | 20/40 | 5 | 2 | 2400 | Low-recoil narrow corridor gun |
| W26 | Breaker CQ | Shotgun | 9 | -2 | 10/22 | 4 | 2 | 2300 | Doors and armor shells but massive report |
| W27 | Bastion M60 | Heavy | 8 | -1 | 95/190 | 45 | 2 | 7800 | Support weapon requires brace or mount to avoid -2 |
| W28 | Seawall 32 | Heavy | 9 | -2 | 60/110 | 20 | 2 | 9900 | Short-range anti-materiel platform, too bulky for casual carry |

## 4.1.4 47 attachment models

| ID | Mod | Slot | Tier | Tactical effect | Cost/tradeoff |
|---|---|---|---|---|---|
| M01 | Witness Dot | optic | LQ | +1 accuracy inside 20m | 100 cr; -1 to hit beyond 20m |
| M02 | Service Reflex | optic | ST | +1 accuracy within effective range | 250 cr; Reflections may reveal shooter |
| M03 | Parallax 2x | optic | ST | ignore -1 range penalty when aimed | 500 cr; Cannot assist point-blank |
| M04 | Longline 4x | optic | RA | ignore -2 extreme lighting penalty at 50m+ with clear sightline | 1300 cr; -1 point-blank |
| M05 | Thermal Sight | optic | RA | see warm silhouettes through light smoke, not walls | 1800 cr; Heat decoys and steam still obstruct |
| M06 | Cold-Logic Glass | optic | EX | recognize one known synthetic AR impostor per scene if optics are calibrated | 5400 cr; Digital provenance remains traceable |
| M07 | Clip-on Camera | optic | LQ | record weapon-facing view for evidence | 90 cr; Recording can expose user |
| M08 | Forensic Witness Rail | optic | RA | capture a timestamped muzzle-view record on Attack | 1200 cr; Loss of device destroys local proof |
| M09 | Low-Flash Hood | barrel | ST | halve muzzle flash visibility at night | 350 cr; +1 maintenance interval cost |
| M10 | Subsonic Suppressor | barrel | ST | reduce sound range, -1 damage | 750 cr; Heat builds; not silent |
| M11 | Baffle Crown | barrel | RA | reduce sound range without damage loss | 1400 cr; Requires specialized rounds |
| M12 | Ported Compensator | barrel | ST | ignore -1 recoil on burst | 400 cr; Audible side blast |
| M13 | Counterweight Shroud | barrel | LQ | ignore -1 first-shot movement penalty | 150 cr; +1 bulk |
| M14 | Precision Lining | barrel | RA | +1 accuracy at 40m+ with aimed shot | 1250 cr; Degrades in salt water |
| M15 | Storm Seal | barrel | RA | negate one environmental weapon jam per scene | 1000 cr; Costs a repair service after salt exposure |
| M16 | Quick-Breach Choke | barrel | ST | +2 damage to doors/cover integrity, not bodies | 470 cr; -1 effective range vs people |
| M17 | Muzzle ID Scrubber | barrel | EX | makes toolmark identification harder by one step | 5100 cr; Still traceable by brass, cameras and ammunition lot |
| M18 | Rough-Tape Grip | grip | LQ | +1 to grip-retention check when wet | 75 cr; Less concealable |
| M19 | Countertension Grip | grip | ST | +1 to one Might check resisting disarm per scene | 260 cr; Extra bulk |
| M20 | Low-Print Frame | grip | RA | reduces fingerprint transfer to grip | 850 cr; Trace still possible via DNA/serial |
| M21 | Shock-isolated Stock | grip | RA | reduce 1 Strain from sustained shooting per fight if augmented | 920 cr; +1 bulk |
| M22 | Folding Stock | grip | ST | ignore rifle point-blank penalty when stock folded | 550 cr; Effective range -10m while folded |
| M23 | Haptic Link | grip | RA | +1 accuracy on aimed shot if linked to implant | 1400 cr; Hackable local wireless pairing |
| M24 | Heritage Match Grip | grip | EX | +2 to maintain Hold/weapon retention in close combat | 4200 cr; Replacement costly |
| M25 | Underbarrel Light | under | LQ | remove -1 low-light penalty up to 15m | 140 cr; Light exposes location |
| M26 | Dual-Spectrum Light | under | ST | remove -2 darkness penalty up to 20m | 600 cr; Not useful in opaque smoke |
| M27 | Fiberline Launcher | under | RA | fire tether up to 12m to fixed point via Interact | 1700 cr; No free Move or grapple |
| M28 | Utility Cutter | under | ST | use Interact to cut a weak chain or cable | 450 cr; Not a melee bonus attack |
| M29 | Pulse Rangefinder | under | RA | +1 aimed attack at 50m+ in clear sight | 1350 cr; Can be jammed |
| M30 | Riot-Mesh Shield | under | RA | +1 cover Defense when braced at fixed position | 2150 cr; Cannot Sprint while deployed |
| M31 | Waterproof Housing | under | ST | operates in standing water without typical electric failure | 800 cr; Adds 1 bulk |
| M32 | Analog Compass | under | LQ | keeps bearing under spoofed local maps | 120 cr; No direct attack bonus |
| M33 | Armor-Piercing Batch | ammo | RA | ignore 1 personal Protection, once per hit | 1900 cr; Restricted; adds forensic trace; -1 ammo stock |
| M34 | Soft-Capture Rounds | ammo | ST | declared nonlethal attacks stop at Down | 410 cr; Lower damage -1, still medically risky |
| M35 | Frangible Wards | ammo | ST | reduce overpenetration hazard around civilians | 360 cr; Damage -1 vs armored |
| M36 | Stormproof Casing | ammo | ST | first wet-environment misfire ignored per fight | 300 cr; Costly replenishment |
| M37 | Trace-Dye Shells | ammo | LQ | mark hit target for forensic follow-up | 90 cr; Easy to identify owner |
| M38 | Quiet-Load Pack | ammo | RA | reduce audible reach with compatible barrel | 980 cr; Damage -1; limited supply |
| M39 | Breach Slugs | ammo | RA | +2 damage to simple doors or light cover | 710 cr; No bonus vs persons |
| M40 | Ceramic Core Rounds | ammo | RA | +1 damage vs synthetic composite armor, never vs people merely classed synth | 1750 cr; Rare and tightly controlled |
| M41 | Low-Flash Match | ammo | EX | no visible muzzle bloom in normal darkness | 4300 cr; Ballistics still identifiable |
| M42 | Panic Button Link | internal | LQ | broadcast a distress ping as part of Interact | 60 cr; Can reveal position |
| M43 | Secure Ownership Lock | internal | ST | blocks casual unauthorized trigger operation | 650 cr; Can obstruct emergency lending |
| M44 | Repair Ledger Tag | internal | ST | produces tamper-evident maintenance records | 400 cr; Law enforcement can subpoena |
| M45 | Fail-Safe Heat Sensor | internal | RA | warn one round before gun overheat lockup | 1350 cr; Can fail if physically smashed |
| M46 | Quoin Signature Core | internal | EX | tamper-evident fire log useful as verified evidence | 5200 cr; Owner/location auditable by court |
| M47 | Concealment Panel | internal | RA | hide a maintenance ID from casual viewing, not forensic scan | 1150 cr; Requires professional installation and can be prosecuted |

## 4.1.5 Example custom loadout
**Ashline service pistol (LQ) + Rough-Tape Grip (LQ):** low cost, retain a weapon in a wet grapple, but worn frame can jam. **Lace MkII (RA) + Service Reflex + Low-Flash Hood + Frangible Wards:** +1 optic modifier plus chassis +1 (max +2); lower visible flash and fewer stray rounds around civilians but damage reduced by 1. **Ridge Longline (EX) + Longline 4x + Storm Seal + Haptic Link + Ceramic Core Rounds:** excellent long-range specialist, requires a costly maintenance base and still reloads in two actions. Neither setup grants more attacks.
