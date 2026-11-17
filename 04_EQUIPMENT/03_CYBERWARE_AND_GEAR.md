# 4.3 Cyberware and Field Gear

> **Part 4 · Equipment** · Chapter 4.3 · `04_EQUIPMENT/03_CYBERWARE_AND_GEAR.md` · Contents: `RULEBOOK.md`
>
> **Use it for:** 24 cyberware versions, 32 field tools, implant slots and servicing (data: `cyberware.json`, `field_gear.json`).
>
> **See also:** 1.1 Core 3d6 Rules (`01_RULES/01_CORE_3D6.md`) · 9.2 Logan Brown's Character Sheet (`09_STATE/LOGAN_BROWN_CHARACTER.md`)

Implants are ultrafine medical engineering, not brass gears, glowing steam cylinders or superpowers. A visible seam or tiny optical flare may betray them in hard light. Surgical complications, cost, proprietary drivers, infection, firmware locks and surveillance make the purchase matter. A PC can maintain at most **4 implant slots** safely; Rare/Exquisite listed systems consume 2 slots. A specialized system cannot stack with a lesser version from its own family. Characters can remove/replace implants only through downtime surgery, not an action in combat. Active use costs the listed Strain and takes an explicit action when it affects the battlefield, unless described as a passive enhancement.

Cyberware changes available techniques or one check, never adds actions. Corporate servicing can be legally dangerous; independent mechanics preserve autonomy at a cost.

**Techniques are training, not implants:** the gun-fu and close-quarters techniques in `01_RULES/07_GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md` occupy no implant slots and are not GHOST modes. How a technique combines with GHOST's Reflex Twin-Strike is set out below.

## 4.3.1 GHOST Adaptive Combat System (Logan Brown's signature implant)
A one-of-a-kind **Exquisite** bilateral implant beneath both palms with filaments along the fingers, invisible under natural-looking skin. It is not sold on the market. It occupies **2 of Logan's 4 safe implant slots**. It gives firearm-handling feedback (grip, trigger, recoil, transitions) and close-contact feedback (grip pressure, counter-grip, disarms, retention), one mode per check, and never changes the action economy, ranges, cover, armor or ammunition. Real restraints, damaged hands, incompatible equipment or interference can limit it when the scene establishes them; never impose a secret malfunction, tracker or control.

**Reflex Twin-Strike.** When any legal Attack (including one using an equipped technique) **hits** and its natural 3d6 show at least one matching pair (a triple counts once), the implant adds one extra physical contact inside the same Attack action:
1. **The technique still resolves in full.** One equipped technique per Attack; the extra contact never repeats the technique's rider.
2. **Same target, automatic.** The extra contact hits the already-hit target with no second roll, Defense test or reaction. Or redirect it to one other visible, reachable, legal target: compare the original Attack total with that target's Defense; it can miss. Never a third target. A firearm contact uses a real extra cartridge from the held weapon (a third round for Two-Silhouette Sweep).
3. **Half normal raw damage:** `max(1, floor(normal raw damage before armor / 2))`, from the weapon or barehanded base plus ordinary ammunition, not from technique trades or critical bonuses. Pistol 4 → 2; barehanded 2 → 1. Check Protection separately for each packet; never merge packets to reach a wound threshold.
4. **Cost:** **+1 Strain per executed contact**, even if armor stops it or a redirected target evades. No contact, no Strain. Implant checks take −2 at Strain 4–5. If a contact brings Strain to 6, the action resolves and then active cyberware shuts down until Recover, cooling or maintenance; at 6 no Twin-Strike triggers, though ordinary Attacks still work. No once-per-scene limit otherwise.
5. **Split-Frame Shot-to-Throw** stays one action: the pistol hit (−1 damage) forces the target to resist TN14 (3d6 + Might + Brawling or Agility + Evasion, defender's choice) or be thrown Grounded within 1 m. A matching-dice hit adds the separate GHOST shot as well, for one extra cartridge and +1 Strain.
6. **Never** an extra Attack action or reaction. A genuine second Attack action still takes −2.

**Ownership and upkeep.** Legal title can't be verified through ordinary records; that is an open question, not proof of theft, debt or a hidden owner. Servicing goes through a specialist technician Johns trusts, paid by case-by-case negotiation in credits and occasional professional favors; nothing is owed until both sides agree. Routine Strain recovery uses the core Recover rules and needs no appointment. A credential check never settles who owns the implant; only a real, authorized inspection or dispute in play can raise that question.

## 4.3.2 24 cyberware versions

| ID | Device | Tier | Slots | Cost | Grounded benefit | Limitation |
|---|---|---:|---:|---:|---|---|
| CY01 | Retinal Skein LQ | LQ | 1 | 650 | view system diagnostics only at touch range; -1 low-light penalty | visible diagnostic projection |
| CY02 | Retinal Skein ST | ST | 1 | 1800 | contrast enhancement: reduce darkness penalty by 1 with working light | eye fatigue after lengthy use |
| CY03 | Retinal Skein RA | RA | 2 | 6000 | thermal cue tagging through light smoke, not walls | 1 Strain when thermal scan is pushed |
| CY04 | Retinal Skein EX | EX | 2 | 15000 | forensic overlay can save annotated view evidence with signed timestamp | requires annual calibration, privacy risk |
| CY05 | Motor Lattice LQ | LQ | 1 | 650 | +1 to one balance check per scene | tremor after fatigue |
| CY06 | Motor Lattice ST | ST | 1 | 1800 | +1 to Athletics for climbing with working footholds | worn joints need monthly service |
| CY07 | Motor Lattice RA | RA | 2 | 6000 | once/scene ignore 2m difficult terrain on a Move | 1 Strain after boosted move |
| CY08 | Motor Lattice EX | EX | 2 | 15000 | +2 to a single athletic recovery check per fight without extra movement | 2 Strain on rapid recovery |
| CY09 | Subdermal Aegis LQ | LQ | 1 | 650 | +1 protection vs shallow cuts outside combat | heat rash risk |
| CY10 | Subdermal Aegis ST | ST | 1 | 1800 | Protection 1, does not stack above total cap | maintenance scan visible |
| CY11 | Subdermal Aegis RA | RA | 2 | 6000 | Protection 2, heavy magnetic scans detect it | -1 Stealth at close inspection |
| CY12 | Subdermal Aegis EX | EX | 2 | 15000 | Protection 2, may ignore one armor wear per session | expensive replacement and visible forensic lattice |
| CY13 | Neural Trace Port LQ | LQ | 1 | 650 | access compatible local diagnostic connector | exposes port if careless |
| CY14 | Neural Trace Port ST | ST | 1 | 1800 | +1 Electronics on physically wired machine | port lockouts on bad use |
| CY15 | Neural Trace Port RA | RA | 2 | 6000 | +2 Intrusion with local access once/scene | 1 Strain after intrusion |
| CY16 | Neural Trace Port EX | EX | 2 | 15000 | securely capture one decrypted device log per session with provenance | 2 Strain and physical service lock |
| CY17 | Vascular Sustain LQ | LQ | 1 | 650 | +1 on one Endurance recovery check | needs dietary additives |
| CY18 | Vascular Sustain ST | ST | 1 | 1800 | stabilizes one Bleed instance on self with Interact | expensive cartridges |
| CY19 | Vascular Sustain RA | RA | 2 | 6000 | once/session reduce severe wound penalty by 1 for 3 rounds | 1 Strain on activation |
| CY20 | Vascular Sustain EX | EX | 2 | 15000 | once/session stay conscious at 1HP after a nonlethal hit that would down you, take severe wound | medical oversight and 2 Strain |
| CY21 | Auditory Mesh LQ | LQ | 1 | 650 | filter a loud blast once/scene | tinnitus after extreme blast |
| CY22 | Auditory Mesh ST | ST | 1 | 1800 | +1 Perception on mechanical noises | broadcast interference |
| CY23 | Auditory Mesh RA | RA | 2 | 6000 | replay 30 seconds of locally recorded audio for own use | 1 Strain when enhanced |
| CY24 | Auditory Mesh EX | EX | 2 | 15000 | +2 to identify direction of one masked sound if sound physically propagates | privacy/data discovery exposure |

## 4.3.3 32 field tools and devices

| ID | Category | Gear | Tier | Credits | Use |
|---|---|---|---|---:|---|
| G01 | Evidence | Analog Chain Kit | LQ | 250 | paper bags, tamper seals, photos, labels |
| G02 | Evidence | Signal Record Box | ST | 780 | records local radio and timestamp fragments |
| G03 | Evidence | Microtrace Case | RA | 1450 | field collection of fibers, coolant and residue |
| G04 | Evidence | Mobile Forensic Rig | EX | 7000 | field comparison with known material databases, not instant identity |
| G05 | Medical | Pocket Clot Pack | LQ | 125 | one stabilization consumable |
| G06 | Medical | Auto-Splint | ST | 530 | supports one severe wound during evacuation |
| G07 | Medical | Surgical Field Tray | RA | 2400 | grants +2 Medicine when powered and sterile |
| G08 | Medical | Mobile Trauma Pod | EX | 9800 | field treatment with power and trained operator |
| G09 | Engineering | Multi-Key Driver | LQ | 100 | basic mechanical repair tool |
| G10 | Engineering | Portable Solder Patch | ST | 350 | local electric repair in dry access |
| G11 | Engineering | Seal-Test Probe | RA | 1750 | detects floodgate and line pressure faults |
| G12 | Engineering | Micro-Mill Case | EX | 5600 | precision machine repair, portable but heavy |
| G13 | Intrusion | Wired Tap Clip | LQ | 210 | physical network contact with exposed port |
| G14 | Intrusion | Credential Emulator | ST | 1100 | spoofs low-grade local service credentials |
| G15 | Intrusion | Caged Relay Case | RA | 3900 | isolated corporate terminal capture |
| G16 | Intrusion | Licensed Forensic Bridge | EX | 8900 | records legal acquisition logs if used properly |
| G17 | Survival | Breather Mask | LQ | 80 | filters street dust, not industrial poison |
| G18 | Survival | Storm Waders | ST | 450 | safe wading in shallow cold floodwater |
| G19 | Survival | Thermal Tent | RA | 1350 | portable warming shelter for two |
| G20 | Survival | Saltwater Rescue Pack | EX | 3400 | rope, float, signal beacon, cold-suit |
| G21 | Security | Door Wedge | LQ | 65 | holds a conventional door briefly |
| G22 | Security | Signal Jammer Local | ST | 1350 | jams short-range local link, including your own |
| G23 | Security | Portable Ballistic Screen | RA | 2200 | deploy light cover for one guarded spot |
| G24 | Security | Armored Evidence Trunk | EX | 4800 | heavy cover for records, hard to carry |
| G25 | Social | Paper ID Wallet | LQ | 95 | keeps verifiable physical documents |
| G26 | Social | Interpreter Earset | ST | 410 | public-language translation with delay |
| G27 | Social | Witness Privacy Hood | RA | 920 | blocks facial cameras, not persons physically present |
| G28 | Social | Portable Legal Notary | EX | 3300 | auditable signatures, does not create citizenship |
| G29 | Mobility | Fiber Rope Reel | LQ | 170 | 12m line, climbing needs anchors |
| G30 | Mobility | Companion Scout Drone | ST | 1350 | 10min local camera feed, zero weapons |
| G31 | Mobility | Cargo Walker | RA | 2500 | quiet two-wheel powered aid carrying heavy case |
| G32 | Mobility | Storm-Track Scooter | EX | 4300 | street transport with exposed rider |

## 4.3.4 Armor and limits
| Armor | Tier | Protection | Credits | Burden |
|---|---|---:|---:|---|
| Salvaged vest | LQ | 1 | 250 | obvious repairs, reduced durability |
| Concealed ballistic jacket | ST | 1 | 900 | normal under streetwear |
| Response tactical vest | ST | 2 | 2300 | -1 Stealth to conceal |
| Seraph composite shell | RA | 3 | 6500 | -1 Agility on Sprint/climb; registered service |
| Quoin articulate armor | EX | 3 | 18000 | no Stealth penalty while motionless; traceable and expensive |

**Concealed lining:** the Standard concealed ballistic jacket can be tailored into existing clothes (as Logan's is, sewn into his suit and duster) at the same price and Protection 1, with no Stealth or Defense change.

Armor from implants and clothing is capped at Protection 4. Drug use or hormonal control cannot multiply actions, heal instantly, or make a person morally responsible for another’s abuse.
