import pathlib,json
root=pathlib.Path(__file__).resolve().parents[1]
# frame / category / skill / damage / accuracy / effective range / max range / magazine / reload actions / slots / cost / feature
weapon_lines='''Kestrel 9|Pistol|Sidearms|4|0|20|50|15|1|optic,barrel,grip,ammo|850|Reliable polymer service pistol; standard carry for investigators
Vanta 11|Pistol|Sidearms|5|-1|18|40|10|1|optic,barrel,grip,ammo|1100|Hard-hitting compact, demanding recoil
Civic 6|Pistol|Sidearms|3|1|16|35|18|1|optic,barrel,grip,ammo|750|Light urban carry, easy to conceal
Ardent PX|Pistol|Sidearms|5|0|25|55|12|1|optic,barrel,grip,ammo|1800|Police preference with smart holster pairing
Lace MkII|Pistol|Sidearms|4|1|22|45|10|1|optic,barrel,grip,ammo|2200|Precision slide and measured trigger
Torrent 50|Pistol|Sidearms|7|-2|15|30|6|1|optic,barrel,grip,ammo|2600|Specialized hand cannon; heavy report
Mori Whisper|Pistol|Sidearms|3|0|15|30|13|1|barrel,grip,ammo|1200|Compact subsonic specialist, low-flash
Ashline Service|Pistol|Sidearms|4|0|20|40|8|1|barrel,grip,ammo|400|Surplus repairable sidearm; easy parts
Keel MP|SMG|Longarms|4|1|28|70|28|1|optic,barrel,grip,ammo|1700|Short weapon with stable controllable pattern
Aster C9|SMG|Longarms|5|0|32|75|25|1|optic,barrel,grip,ammo|2300|Corporate compact automatic weapon
Pilgrim 22|SMG|Longarms|4|0|25|60|32|1|optic,barrel,grip,ammo|1600|Dock-carried folding stock
Liminal PDW|SMG|Longarms|5|1|35|90|24|1|optic,barrel,grip,ammo|3100|Bodyguard longarm with short sightline
Tide 3|SMG|Longarms|3|1|22|50|40|1|optic,barrel,grip,ammo|1300|Low-pressure security pattern
Quoin 8|SMG|Longarms|5|-1|30|70|36|1|optic,barrel,grip,ammo|1900|Rapid cycling but difficult maintenance
Northstar AR|Rifle|Longarms|6|0|90|220|30|1|optic,barrel,grip,under,ammo|3200|Ordinary precision service rifle
Siltway M2|Rifle|Longarms|5|1|80|180|30|1|optic,barrel,grip,under,ammo|2800|Dock rescue patrol carbine
Vesper DMR|Rifle|Longarms|7|-1|140|330|15|1|optic,barrel,grip,under,ammo|5100|Semi-auto marksman platform
Harlow X4|Rifle|Longarms|6|1|110|260|24|1|optic,barrel,grip,under,ammo|5900|Precise rare receiver with heat needs
Dawn Scout|Rifle|Longarms|5|1|100|230|20|1|optic,barrel,grip,under,ammo|3500|Lightweight folding reconnaissance rifle
Ridge Longline|Rifle|Longarms|8|-2|200|500|8|2|optic,barrel,grip,under,ammo|6200|Heavy precision rifle, slow reload
Skiff BR|Rifle|Longarms|7|0|110|280|20|1|optic,barrel,grip,under,ammo|4300|Salt-resistant battle rifle
Blackbay 45|Rifle|Longarms|6|0|80|200|36|1|optic,barrel,grip,under,ammo|3800|Police contract weapon, easy tracing
Dockhammer 12|Shotgun|Longarms|8|-1|12|26|6|2|optic,barrel,grip,ammo|1400|Tight shell spread, two action tube refill
Rainmaker 8|Shotgun|Longarms|7|0|18|35|8|1|optic,barrel,grip,ammo|2600|Magazine-fed tactical shotgun
Hushline 20|Shotgun|Longarms|6|1|20|40|5|2|optic,barrel,grip,ammo|2400|Low-recoil narrow corridor gun
Breaker CQ|Shotgun|Longarms|9|-2|10|22|4|2|barrel,grip,ammo|2300|Doors and armor shells but massive report
Bastion M60|Heavy|Heavy Weapons|8|-1|95|190|45|2|optic,barrel,grip,under,ammo|7800|Support weapon requires brace or mount to avoid -2
Seawall 32|Heavy|Heavy Weapons|9|-2|60|110|20|2|optic,barrel,grip,under,ammo|9900|Short-range anti-materiel platform, too bulky for casual carry'''
weapons=[]
for i,line in enumerate(weapon_lines.splitlines(),1):
 a=line.split('|');assert len(a)==12,(i,a)
 n,typ,skill,dmg,acc,ran,mran,mag,reload,slots,cost,feat=a
 weapons.append(dict(id=f'W{i:02d}',name=n,category=typ,skill=skill,damage=int(dmg),accuracy=int(acc),effective_m=int(ran),max_m=int(mran),capacity=int(mag),reload_actions=int(reload),compatible_slots=slots.split(','),base_cost=int(cost),identity=feat))
assert len(weapons)==28
# name | slot | tier | effect | drawback | credits
mod_lines='''Witness Dot|optic|LQ|+1 accuracy inside 20m|-1 to hit beyond 20m|100
Service Reflex|optic|ST|+1 accuracy within effective range|Reflections may reveal shooter|250
Parallax 2x|optic|ST|ignore -1 range penalty when aimed|Cannot assist point-blank|500
Longline 4x|optic|RA|ignore -2 extreme lighting penalty at 50m+ with clear sightline|-1 point-blank|1300
Thermal Sight|optic|RA|see warm silhouettes through light smoke, not walls|Heat decoys and steam still obstruct|1800
Cold-Logic Glass|optic|EX|recognize one known synthetic AR impostor per scene if optics are calibrated|Digital provenance remains traceable|5400
Clip-on Camera|optic|LQ|record weapon-facing view for evidence|Recording can expose user|90
Forensic Witness Rail|optic|RA|capture a timestamped muzzle-view record on Attack|Loss of device destroys local proof|1200
Low-Flash Hood|barrel|ST|halve muzzle flash visibility at night|+1 maintenance interval cost|350
Subsonic Suppressor|barrel|ST|reduce sound range, -1 damage|Heat builds; not silent|750
Baffle Crown|barrel|RA|reduce sound range without damage loss|Requires specialized rounds|1400
Ported Compensator|barrel|ST|ignore -1 recoil on burst|Audible side blast|400
Counterweight Shroud|barrel|LQ|ignore -1 first-shot movement penalty|+1 bulk|150
Precision Lining|barrel|RA|+1 accuracy at 40m+ with aimed shot|Degrades in salt water|1250
Storm Seal|barrel|RA|negate one environmental weapon jam per scene|Costs a repair service after salt exposure|1000
Quick-Breach Choke|barrel|ST|+2 damage to doors/cover integrity, not bodies|-1 effective range vs people|470
Muzzle ID Scrubber|barrel|EX|makes toolmark identification harder by one step|Still traceable by brass, cameras and ammunition lot|5100
Rough-Tape Grip|grip|LQ|+1 to grip-retention check when wet|Less concealable|75
Countertension Grip|grip|ST|+1 to one Might check resisting disarm per scene|Extra bulk|260
Low-Print Frame|grip|RA|reduces fingerprint transfer to grip|Trace still possible via DNA/serial|850
Shock-isolated Stock|grip|RA|reduce 1 Strain from sustained shooting per fight if augmented|+1 bulk|920
Folding Stock|grip|ST|ignore rifle point-blank penalty when stock folded|Effective range -10m while folded|550
Haptic Link|grip|RA|+1 accuracy on aimed shot if linked to implant|Hackable local wireless pairing|1400
Heritage Match Grip|grip|EX|+2 to maintain Hold/weapon retention in close combat|Replacement costly|4200
Underbarrel Light|under|LQ|remove -1 low-light penalty up to 15m|Light exposes location|140
Dual-Spectrum Light|under|ST|remove -2 darkness penalty up to 20m|Not useful in opaque smoke|600
Fiberline Launcher|under|RA|fire tether up to 12m to fixed point via Interact|No free Move or grapple|1700
Utility Cutter|under|ST|use Interact to cut a weak chain or cable|Not a melee bonus attack|450
Pulse Rangefinder|under|RA|+1 aimed attack at 50m+ in clear sight|Can be jammed|1350
Riot-Mesh Shield|under|RA|+1 cover Defense when braced at fixed position|Cannot Sprint while deployed|2150
Waterproof Housing|under|ST|operates in standing water without typical electric failure|Adds 1 bulk|800
Analog Compass|under|LQ|keeps bearing under spoofed local maps|No direct attack bonus|120
Armor-Piercing Batch|ammo|RA|ignore 1 personal Protection, once per hit|Restricted; adds forensic trace; -1 ammo stock|1900
Soft-Capture Rounds|ammo|ST|declared nonlethal attacks stop at Down|Lower damage -1, still medically risky|410
Frangible Wards|ammo|ST|reduce overpenetration hazard around civilians|Damage -1 vs armored|360
Stormproof Casing|ammo|ST|first wet-environment misfire ignored per fight|Costly replenishment|300
Trace-Dye Shells|ammo|LQ|mark hit target for forensic follow-up|Easy to identify owner|90
Quiet-Load Pack|ammo|RA|reduce audible reach with compatible barrel|Damage -1; limited supply|980
Breach Slugs|ammo|RA|+2 damage to simple doors or light cover|No bonus vs persons|710
Ceramic Core Rounds|ammo|RA|+1 damage vs synthetic composite armor, never vs people merely classed synth|Rare and tightly controlled|1750
Low-Flash Match|ammo|EX|no visible muzzle bloom in normal darkness|Ballistics still identifiable|4300
Panic Button Link|internal|LQ|broadcast a distress ping as part of Interact|Can reveal position|60
Secure Ownership Lock|internal|ST|blocks casual unauthorized trigger operation|Can obstruct emergency lending|650
Repair Ledger Tag|internal|ST|produces tamper-evident maintenance records|Law enforcement can subpoena|400
Fail-Safe Heat Sensor|internal|RA|warn one round before gun overheat lockup|Can fail if physically smashed|1350
Quoin Signature Core|internal|EX|tamper-evident fire log useful as verified evidence|Owner/location auditable by court|5200
Concealment Panel|internal|RA|hide a maintenance ID from casual viewing, not forensic scan|Requires professional installation and can be prosecuted|1150'''
mods=[]
for i,line in enumerate(mod_lines.splitlines(),1):
 a=line.split('|');assert len(a)==6,(i,a)
 n,slot,tier,effect,drawback,cost=a
 mods.append(dict(id=f'M{i:02d}',name=n,slot=slot,tier=tier,effect=effect,drawback=drawback,cost=int(cost)))
assert len(mods)==47,len(mods)
# cyber: 6 lines / 4 tier variants = 24
cyber_base=[
 ('Retinal Skein','ocular',['view system diagnostics only at touch range; -1 low-light penalty','contrast enhancement: reduce darkness penalty by 1 with working light','thermal cue tagging through light smoke, not walls','forensic overlay can save annotated view evidence with signed timestamp'],['visible diagnostic projection','eye fatigue after lengthy use','1 Strain when thermal scan is pushed','requires annual calibration, privacy risk']),
 ('Motor Lattice','motor',['+1 to one balance check per scene','+1 to Athletics for climbing with working footholds','once/scene ignore 2m difficult terrain on a Move','+2 to a single athletic recovery check per fight without extra movement'],['tremor after fatigue','worn joints need monthly service','1 Strain after boosted move','2 Strain on rapid recovery']),
 ('Subdermal Aegis','dermal',['+1 protection vs shallow cuts outside combat','Protection 1, does not stack above total cap','Protection 2, heavy magnetic scans detect it','Protection 2, may ignore one armor wear per session'],['heat rash risk','maintenance scan visible','-1 Stealth at close inspection','expensive replacement and visible forensic lattice']),
 ('Neural Trace Port','neural',['access compatible local diagnostic connector','+1 Electronics on physically wired machine','+2 Intrusion with local access once/scene','securely capture one decrypted device log per session with provenance'],['exposes port if careless','port lockouts on bad use','1 Strain after intrusion','2 Strain and physical service lock']),
 ('Vascular Sustain','medical',['+1 on one Endurance recovery check','stabilizes one Bleed instance on self with Interact','once/session reduce severe wound penalty by 1 for 3 rounds','once/session stay conscious at 1HP after a nonlethal hit that would down you, take severe wound'],['needs dietary additives','expensive cartridges','1 Strain on activation','medical oversight and 2 Strain']),
 ('Auditory Mesh','sensory',['filter a loud blast once/scene','+1 Perception on mechanical noises','replay 30 seconds of locally recorded audio for own use','+2 to identify direction of one masked sound if sound physically propagates'],['tinnitus after extreme blast','broadcast interference','1 Strain when enhanced','privacy/data discovery exposure'])]
cyber=[]
for base,part,effects,drawbacks in cyber_base:
 for t,(code,price) in enumerate([('LQ',650),('ST',1800),('RA',6000),('EX',15000)]):
  cyber.append(dict(id=f'CY{len(cyber)+1:02d}',name=f'{base} {code}',family=base,category=part,tier=code,cost=price,effect=effects[t],limitation=drawbacks[t],implant_slots=1 if t<2 else 2))
assert len(cyber)==24
gear_base=[
 ('Evidence','Analog Chain Kit','paper bags, tamper seals, photos, labels',250),('Evidence','Signal Record Box','records local radio and timestamp fragments',780),('Evidence','Microtrace Case','field collection of fibers, coolant and residue',1450),('Evidence','Mobile Forensic Rig','field comparison with known material databases, not instant identity',7000),
 ('Medical','Pocket Clot Pack','one stabilization consumable',125),('Medical','Auto-Splint','supports one severe wound during evacuation',530),('Medical','Surgical Field Tray','grants +2 Medicine when powered and sterile',2400),('Medical','Mobile Trauma Pod','field treatment with power and trained operator',9800),
 ('Engineering','Multi-Key Driver','basic mechanical repair tool',100),('Engineering','Portable Solder Patch','local electric repair in dry access',350),('Engineering','Seal-Test Probe','detects floodgate and line pressure faults',1750),('Engineering','Micro-Mill Case','precision machine repair, portable but heavy',5600),
 ('Intrusion','Wired Tap Clip','physical network contact with exposed port',210),('Intrusion','Credential Emulator','spoofs low-grade local service credentials',1100),('Intrusion','Caged Relay Case','isolated corporate terminal capture',3900),('Intrusion','Licensed Forensic Bridge','records legal acquisition logs if used properly',8900),
 ('Survival','Breather Mask','filters street dust, not industrial poison',80),('Survival','Storm Waders','safe wading in shallow cold floodwater',450),('Survival','Thermal Tent','portable warming shelter for two',1350),('Survival','Saltwater Rescue Pack','rope, float, signal beacon, cold-suit',3400),
 ('Security','Door Wedge','holds a conventional door briefly',65),('Security','Signal Jammer Local','jams short-range local link, including your own',1350),('Security','Portable Ballistic Screen','deploy light cover for one guarded spot',2200),('Security','Armored Evidence Trunk','heavy cover for records, hard to carry',4800),
 ('Social','Paper ID Wallet','keeps verifiable physical documents',95),('Social','Interpreter Earset','public-language translation with delay',410),('Social','Witness Privacy Hood','blocks facial cameras, not persons physically present',920),('Social','Portable Legal Notary','auditable signatures, does not create citizenship',3300),
 ('Mobility','Fiber Rope Reel','12m line, climbing needs anchors',170),('Mobility','Companion Scout Drone','10min local camera feed, zero weapons',1350),('Mobility','Cargo Walker','quiet two-wheel powered aid carrying heavy case',2500),('Mobility','Storm-Track Scooter','street transport with exposed rider',4300)]
gear=[]
for i,(category,name,effect,cost) in enumerate(gear_base,1):
 tier=['LQ','ST','RA','EX'][(i-1)%4]
 gear.append(dict(id=f'G{i:02d}',category=category,name=name,tier=tier,cost=cost,effect=effect,consumable=name in {'Pocket Clot Pack','Multi-Key Driver'} and name=='Pocket Clot Pack'))
assert len(gear)==32
for name,data in [('weapons',weapons),('attachments',mods),('cyberware',cyber),('field_gear',gear)]:
 (root/'04_EQUIPMENT'/f'{name}.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')

weapon_header='''# Weapon frames and modular construction — Keeper / Player reference

## System limits
Weapons are advanced **ballistic** instruments, not magical rayguns. The chassis determines damage, rate, size, capacity and baseline range. Every frame has one of four conditions: pristine, maintained, worn (-1 to attacks after prolonged combat), or broken (requires repair). Lower Quality frames start worn and may jam on natural 3. Standard are maintained, Rare offer one specialized feature from a manufacturer and Exquisite allow one chosen signature upgrade that must be an attachment-like non-action benefit. **No tier provides extra actions.**

**Construction:** choose a base frame, choose its frame quality, then install slot-compatible parts from `attachments.json`. LQ frames 1 active attachment slot, Standard 2, Rare 3, Exquisite 4. A frame's `compatible_slots` lists slot TYPES, not how many times each slot can be filled. Only one part from each named slot; `internal` can be used on any Rare/Exquisite weapon if available. Remove incompatible mods when swapping frame. Two accessories with the same bonus do not stack; total weapon-borne to-hit modifier capped +2, damage boost capped +2, personal armor bypass capped 1, and net situational modifier from all sources capped ±3. Mods do not make an impossible range or shot possible. An Exquisite weapon is still physically identifiable and legally controlled.

**Costs:** frame table prices are Standard. LQ ×0.5, Rare ×2.5, Exquisite ×6. Parts add listed price. A used weapon's history, registered serial, ammo lot, maintenance and sale record all create evidence; illegal parts raise heat if noticed. Every player has to pay service and ammo costs after prolonged combat. Ammo magazine = 1/15 of Standard frame cost rounded to nearest 10 credits, minimum 50; specialized ammo replaces ordinary stock and costs extra. Gun safety: drawing a weapon in public has legal consequences even if nobody is hit.

**Attachments** can be installed in downtime with Engineering TN12; licensed service usually succeeds automatically for fee, illegal Rare/Exquisite work TN14/16. Failure costs parts or advances suspicion, not an arbitrary explosion. Repair and reload respect the two-action system.

## 28 standard-frame weapons

| ID | Weapon | Class | Damage | Accuracy | Effective/max m | Magazine | Reload actions | ST price | Role |
|---|---|---|---:|---:|---|---:|---:|---:|---|
'''
weapon_header+='\n'.join(f'| {w["id"]} | {w["name"]} | {w["category"]} | {w["damage"]} | {w["accuracy"]:+d} | {w["effective_m"]}/{w["max_m"]} | {w["capacity"]} | {w["reload_actions"]} | {w["base_cost"]} | {w["identity"]} |' for w in weapons)
weapon_header+='\n\n## 47 attachment models\n\n| ID | Mod | Slot | Tier | Tactical effect | Cost/tradeoff |\n|---|---|---|---|---|---|\n'
weapon_header+='\n'.join(f'| {m["id"]} | {m["name"]} | {m["slot"]} | {m["tier"]} | {m["effect"]} | {m["cost"]} cr; {m["drawback"]} |' for m in mods)
weapon_header+='\n\n## Example custom loadout\n**Ashline service pistol (LQ) + Rough-Tape Grip (LQ):** low cost, retain a weapon in a wet grapple, but worn frame can jam. **Lace MkII (RA) + Service Reflex + Secure Ownership Lock + Frangible Wards:** +1 optic modifier plus chassis +1 (max +2); fewer stray rounds around civilians but damage reduced by 1. **Ridge Longline (EX) + Longline 4x + Storm Seal + Haptic Link + Ceramic Core Rounds:** excellent long-range specialist, requires a costly maintenance base and still reloads in two actions. Neither setup grants more attacks.\n'
(root/'04_EQUIPMENT/WEAPONS_AND_MODS.md').write_text(weapon_header)
cyber_header='''# Cyberware and field gear — modern, discreet and consequential

Implants are ultrafine medical engineering, not brass gears, glowing steam cylinders or superpowers. A visible seam or tiny optical flare may betray them in hard light. Surgical complications, cost, proprietary drivers, infection, firmware locks and surveillance make the purchase matter. A PC can maintain at most **4 implant slots** safely; Rare/Exquisite listed systems consume 2 slots. A specialized system cannot stack with a lesser version from its own family. Characters can remove/replace implants only through downtime surgery, not an action in combat. Active use costs the listed Strain and takes an explicit action when it affects the battlefield, unless described as a passive enhancement.

Cyberware changes available techniques or one check, never adds actions. Corporate servicing can be legally dangerous; independent mechanics preserve autonomy at a cost.

## 24 cyberware versions

| ID | Device | Tier | Slots | Cost | Grounded benefit | Limitation |
|---|---|---:|---:|---:|---|---|
'''
cyber_header+='\n'.join(f'| {c["id"]} | {c["name"]} | {c["tier"]} | {c["implant_slots"]} | {c["cost"]} | {c["effect"]} | {c["limitation"]} |' for c in cyber)
cyber_header+='\n\n## 32 field tools and devices\n\n| ID | Category | Gear | Tier | Credits | Use |\n|---|---|---|---|---:|---|\n'
cyber_header+='\n'.join(f'| {g["id"]} | {g["category"]} | {g["name"]} | {g["tier"]} | {g["cost"]} | {g["effect"]} |' for g in gear)
cyber_header+='\n\n## Armor and limits\n| Armor | Tier | Protection | Credits | Burden |\n|---|---|---:|---:|---|\n| Salvaged vest | LQ | 1 | 250 | obvious repairs, reduced durability |\n| Concealed ballistic jacket | ST | 1 | 900 | normal under streetwear |\n| Response tactical vest | ST | 2 | 2300 | -1 Stealth to conceal |\n| Seraph composite shell | RA | 3 | 6500 | -1 Agility on Sprint/climb; registered service |\n| Quoin articulate armor | EX | 3 | 18000 | no Stealth penalty while motionless; traceable and expensive |\n\nArmor from implants and clothing is capped at Protection 4. Drug use or hormonal control cannot multiply actions, heal instantly, or make a person morally responsible for another’s abuse.\n'
(root/'04_EQUIPMENT/CYBERWARE_AND_GEAR.md').write_text(cyber_header)
print(len(weapons),len(mods),len(cyber),len(gear))
