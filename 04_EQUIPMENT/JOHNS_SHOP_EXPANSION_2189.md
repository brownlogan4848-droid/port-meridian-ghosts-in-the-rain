# JOHNS' SHOP — RAIN MARKET EXPANSION 2189

**Out-of-game equipment source extension, no campaign clock or purchases.** All **174 new distinct items** are stored in `JOHNS_SHOP_EXPANSION_2189.json` with full cost, tags, tier, mechanical use and tradeoff. Counts: Cyberware 32; Firearms 24; Melee 16; Gun mods 32; Melee mods 16; Field gear 32; Armor 12; Vehicle mods 10. All previous items, character choices and prices remain valid. `JOHNS_SHOP.md` is the player-facing master index.

## Rules, balance and rarity

- **LQ** Lower Quality is affordable but worn/inconsistent; **ST** standard is stable; **RA** Rare is specialist and maintainable with parts; **EX** Exquisite is expensive, traceable and specialized, *not* magical or another action.
- Each of the 24 new firearms and 16 new melee frames lists a **ST base price**. Buyer may request LQ ×0.5, RA ×2.5, or EX ×6 as in the existing rules. These variants change build slot capacity 1/2/3/4 and normal quality characteristics, **not listed raw damage/accuracy/range or action economy**. Only one compatible mod per slot family, with existing mod caps.
- **32 new implants** across **eight complete 4-rarity families**. LQ/ST consume one implant slot; RA/EX two. Four safe slots maximum; cannot stack a lesser version in one family. Logan's GHOST occupies 2/4. Active cyberware requires real trigger/action/Strain noted and trained specialist for surgery; no detection of souls, perfect memories or synthetic nature.
- **32 new firearm modifications** occupy named compatible slots (optic, barrel, grip, under, ammo, internal), **16 new melee modifications** occupy matching melee slot types. Mod tier is fixed. The existing +2 weapon-borne hit, +2 damage, 1 personal Protection bypass and ±3 circumstance caps remain. No mod grants a bonus Attack, free reload, or auto-GHOST.
- **32 new field gear items** (Evidence, Medical, Engineering, Intrusion, Survival, Security, Social, Mobility; four rarities in each), **12 armor models** (three families × four tiers), and **10 vehicle-bay modules**. Armor Protection is nonstacking; the single relevant worn armor's listed P is the base and protective effects only apply to physically covered areas. Heavy armor's movement, stealth and social disadvantages matter. Vehicle parts use existing 2 ST / 1 LQ / 3 RA / 4 EX chassis bay limit, one each bay family. The NIGHTSHADE-9 already has four fixed bays filled; swapping is physical downtime, not a free fifth bay.
- Existing consumables and specialty ammo require real stock, physical installation and re-supply; prices are listed component/package prices, not infinite rounds. Any one-shot kit used cannot be reused without restock.
- The shop is **a sourcing and bargaining interface**; 2189 scarcity, district access, serials, witnesses, labor fees, controlled parts, transit delays and real consequences persist. Canonical Johns is a friend and dealer, **not the surgeon** and not a guaranteed discount/favor source. No item changes Logan's fixed character sheet, four equipped techniques, implants or weapon origin.
- **Read live credit balance from `09_STATE/CURRENT_CAMPAIGN_STATE.md`** and only deduct when player explicitly accepts a verified available offer in-game. Shop browsing/quotes are OOG. Do not progress Round7, clocks or cases.

## Build pathways

| Build direction | Suggested distinct items | Advantage and cost |
|---|---|---|
| **Grappler / capture** | Friction Tendons, Sumphook Grapple, Restraint Keeper, Civic Pulse Cuffs | Better holds/retention, but nonlethal is never guaranteed harmless |
| **Rain scout** | Clockbone Gyro, Salt-Glare Polarizer, Gutterline Sling, Single-Anchor Descent Rig | Reach and information at the cost of real anchors and exposed movements |
| **Forensic hunter** | Pulse-Thread Recall, Double-Witness Optic, Rain-Silt Sample Carousel, Sealed Road-Custody Vault | Better chain-of-custody leads, not automatic proof or sealed-record access |
| **Rescue medic** | Siltlung Filter, Transit Neck Brace, Harbor Response Litter, Trauma Cabin Restraints | Keeps people alive, but needs operators and vulnerable setup time |
| **Courier / pursuit** | Harbor Pin 9, Turnout Traffic Lidar, Wet-Lane Torque Bias | Better urban turns and escort work with traffic and battery limits |
| **Quiet operator** | Tern Undercoat, Rubber Quiet Sleeve, Plainclothes Contour | Reduced conspicuousness, not invisibility or undetectable gunfire |
| **Defensive escort** | Chorus 24, Civic Shield vest, Civic Cover Tripod, Safety-Backstop Load | Focus on civilians and holding ground with bulky restrictions |
| **Storm breach** | Dredge 11, Ferrule Door Wedge, Hull-Rivet Reader, Breachward Choke | Strong against barriers but noisy and traceable |
| **Mediator / witness** | Union Mediation Recorder, Witness Comfort Screen, Neutral-Language Card Set | Better consent/custody and trust opportunities without mental compulsion |

**Purchases are modular and optional.** These are playstyle examples, not predefined classes or mandatory missions.

## Cyberware (32)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JCY001 | Friction Tendons LQ | LQ | 700 | +1 to one wet grip-retention check per scene | Sensation dulls after long use |
| JCY002 | Friction Tendons ST | ST | 1,950 | +1 to one Brawling disarm-resistance check per fight | Tendons need monthly tensioning |
| JCY003 | Friction Tendons RA | RA | 6,400 | Once/scene ignore one -1 slippery-hand penalty on a physical contact check | 1 Strain when overriding slip response |
| JCY004 | Friction Tendons EX | EX | 15,800 | +2 to one climb or grapple retention check per scene, not an Attack | 2 Strain on intensive override |
| JCY005 | Siltlung Filter LQ | LQ | 650 | +1 Endurance vs ordinary street dust once/scene | Not a poison respirator |
| JCY006 | Siltlung Filter ST | ST | 1,850 | Reduce one -1 breathing penalty from non-toxic mist when filter fitted | Filter cartridge upkeep |
| JCY007 | Siltlung Filter RA | RA | 6,100 | Once/scene ignore one -1 exertion penalty in breathable particulate air | 1 Strain when boosted; not underwater breathing |
| JCY008 | Siltlung Filter EX | EX | 15,300 | +2 to one Endurance test in heavy nonlethal airborne particulates once/session | 2 Strain and expensive replaceable membranes |
| JCY009 | Clockbone Gyro LQ | LQ | 750 | +1 to one stable-footing check per scene | Audible joint click in silence |
| JCY010 | Clockbone Gyro ST | ST | 1,900 | +1 to one stand-your-ground check against shove/scene | -1 subtle movement when calibration drifts |
| JCY011 | Clockbone Gyro RA | RA | 6,200 | Once/scene ignore one -1 balance penalty on an actual platform | 1 Strain on stabilization |
| JCY012 | Clockbone Gyro EX | EX | 15,500 | +2 to one controlled fall-arrest or landing check per session | 2 Strain and frequent bearing service |
| JCY013 | Pulse-Thread Recall LQ | LQ | 680 | Timestamp one manually noted sound/event per scene | No external recording; false memories possible |
| JCY014 | Pulse-Thread Recall ST | ST | 1,800 | +1 to one memory-of-observed-sequence check/scene | Subject to memory distortion |
| JCY015 | Pulse-Thread Recall RA | RA | 6,300 | Replay one 10-second self-observed sensory sequence once/scene | 1 Strain; replay not corroboration |
| JCY016 | Pulse-Thread Recall EX | EX | 15,200 | +2 on one reconstruction check/session using your OWN recorded sequence | 2 Strain; logged provenance and privacy exposure |
| JCY017 | Thermal Drift Skin LQ | LQ | 730 | +1 to one cold-exposure recovery check | Needs battery; no thermal invisibility |
| JCY018 | Thermal Drift Skin ST | ST | 2,050 | Ignore one -1 cold-hand tool handling penalty/scene | Visible skin seam |
| JCY019 | Thermal Drift Skin RA | RA | 6,500 | Once/scene reduce cold environmental Strain consequence by 1 (minimum 0) | 1 Strain to regulate; cannot ignore immersion |
| JCY020 | Thermal Drift Skin EX | EX | 16,000 | Once/session +2 to an Endurance check against hypothermic exposure | 2 Strain; expensive membrane patches |
| JCY021 | Signal Etiquette Node LQ | LQ | 670 | Identify whether a local connection is physically wired | No access to locked data |
| JCY022 | Signal Etiquette Node ST | ST | 1,850 | Flag one malformed local handshake per scene | Corporate equipment may reject handshake |
| JCY023 | Signal Etiquette Node RA | RA | 6,150 | +1 Electronics to verify one physically connected device origin/scene | 1 Strain; not a universal hack |
| JCY024 | Signal Etiquette Node EX | EX | 15,600 | Securely timestamp one local handshake for independent forensic inspection/session | 2 Strain; owner address logged |
| JCY025 | Anchor-Point Sense LQ | LQ | 710 | +1 to spot one real climbing anchor in reach/scene | No hidden-wall sensing |
| JCY026 | Anchor-Point Sense ST | ST | 1,900 | +1 Engineering to evaluate one rope anchor/scene | Requires touch or clear light |
| JCY027 | Anchor-Point Sense RA | RA | 6,350 | Once/scene ignore one -1 visibility penalty when assessing an accessible structural anchor | 1 Strain on load estimate |
| JCY028 | Anchor-Point Sense EX | EX | 15,700 | +2 to one real rope-rescue anchor check/session | 2 Strain; cannot create solid anchor |
| JCY029 | Vigil Quiet Loop LQ | LQ | 690 | +1 to one Nerve check against sudden loud alarm/scene | Dulls ambient music; social cues remain human |
| JCY030 | Vigil Quiet Loop ST | ST | 1,950 | Reduce one -1 distraction penalty on a nonattack check/scene | Post-use headache |
| JCY031 | Vigil Quiet Loop RA | RA | 6,450 | Once/scene +1 to one focused forensic check despite audible chaos | 1 Strain; cannot bypass Stress or morale |
| JCY032 | Vigil Quiet Loop EX | EX | 15,900 | Once/session +2 to one focused noncombat check while threatened | 2 Strain and temporary sensory fatigue |

## Firearms (24)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JW001 | Borrowed Light 7 | ST frame; LQ/RA/EX variants | 620 | Compact recorder-ready patrol pistol | Magazine serial is easily traced |
| JW002 | Rook 13 | ST frame; LQ/RA/EX variants | 940 | Grippy retention pistol for dock use | Tall sights snag clothing |
| JW003 | Stave 45 | ST frame; LQ/RA/EX variants | 1,480 | Compact hard punch at arm-length | Sharp recoil and bright muzzle flash |
| JW004 | Tern Undercoat | ST frame; LQ/RA/EX variants | 1,050 | Low-profile concealed backup | Slow target recovery at range |
| JW005 | Loom 19 | ST frame; LQ/RA/EX variants | 2,350 | Mechanically consistent scoped field sidearm | Costly matched slide maintenance |
| JW006 | Saltline Breaker | ST frame; LQ/RA/EX variants | 1,650 | Rugged storm-corrosion sidearm | Heavy for concealed carry |
| JW007 | Mothglass MP | ST frame; LQ/RA/EX variants | 1,550 | Stable low-recoil close-range platform | Plastic feed lips need replacement |
| JW008 | Graft Ratchet | ST frame; LQ/RA/EX variants | 1,400 | Mechanically simple salvage machine carbine | Loud feed and bulky frame |
| JW009 | Chorus 24 | ST frame; LQ/RA/EX variants | 2,050 | Urban escort weapon with balanced shoulder stock | Hard to conceal near civilians |
| JW010 | Harbor Pin 9 | ST frame; LQ/RA/EX variants | 2,250 | Light reliable moving-guard pattern | Magazine replacement costly |
| JW011 | Spindle 70 | ST frame; LQ/RA/EX variants | 2,950 | Compact sensor-rail observation rifle | Poor sustained fire cooling |
| JW012 | Ashbrook 6 | ST frame; LQ/RA/EX variants | 3,450 | Seawall patrol marksman carbine | Salt traps in receiver channels |
| JW013 | Pilaster 4 | ST frame; LQ/RA/EX variants | 2,600 | Light narrow-architecture security rifle | Bulky stock in stairwells |
| JW014 | Parish Ledger | ST frame; LQ/RA/EX variants | 4,500 | Small-mag forensic marksman platform | Audible action and costly parts |
| JW015 | Dredge 11 | ST frame; LQ/RA/EX variants | 4,800 | Armored-dock anti-cover longarm | Heavy and attracts patrol attention |
| JW016 | Saint Coil Responder | ST frame; LQ/RA/EX variants | 1,720 | Tight-spread corridor defensive shotgun | Two paid actions to reload tube |
| JW017 | Barge Maw 10 | ST frame; LQ/RA/EX variants | 1,950 | Harsh short-range breach tube | Two paid reload actions; extreme report |
| JW018 | Quiet Quay 16 | ST frame; LQ/RA/EX variants | 2,150 | Compact rescue security gun | Underpowered against heavy covers |
| JW019 | Crownfall 4 | ST frame; LQ/RA/EX variants | 2,480 | Magazine-fed hard corridor defensive | Large muzzle bloom and footprint |
| JW020 | Ferryman Coil | ST frame; LQ/RA/EX variants | 6,900 | Portable mounted support rifle | Unbraced -2 attack; two-action reload |
| JW021 | Harbor Bell | ST frame; LQ/RA/EX variants | 8,850 | Industrial structural breach launcher (ballistic) | Requires brace/mount; heat warning; two-action reload |
| JW022 | Nacre 12 | ST frame; LQ/RA/EX variants | 980 | Civilian-sensitive low-recoil pistol | Low raw damage vs armor |
| JW023 | Griefline 30 | ST frame; LQ/RA/EX variants | 2,750 | Maintained high-capacity service automatic | Magazine prominent under coat |
| JW024 | Kiteglass DMR | ST frame; LQ/RA/EX variants | 5,200 | Long-lane semi-automatic marksman rifle | Two-action reload and strong report |

## Melee (16)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JC001 | Sumphook Grapple | ST frame; LQ/RA/EX variants | 420 | Hooks clothing for real Hold checks; no automatic Hold | May catch on cables |
| JC002 | Ashborough Safety Cosh | ST frame; LQ/RA/EX variants | 350 | Compact nonlethal-design baton | Can still cause serious injury |
| JC003 | Night-Tide Rescue Pick | ST frame; LQ/RA/EX variants | 680 | Can break weak panel seals using Interact | Sharp tool obvious at checkpoints |
| JC004 | Mudline Cleaver | ST frame; LQ/RA/EX variants | 610 | Useful for rope and tarp cutting | Catches on heavy fabrics |
| JC005 | Lantern Flexstaff | ST frame; LQ/RA/EX variants | 980 | Collapsible distance-control pole | Not suitable in confined cars |
| JC006 | Keel-Guard Knuckle Frame | ST frame; LQ/RA/EX variants | 590 | Rigid cover for gripping fingers | Leaves distinctive impact trace |
| JC007 | Spearpoint Pryblade | ST frame; LQ/RA/EX variants | 850 | Pry tool usable against loose service panels | Clangs loudly on metal |
| JC008 | Courier Glass Shard | ST frame; LQ/RA/EX variants | 1,240 | Ceramic slipknife with low metal signature | Still visible to ordinary searches |
| JC009 | Sable Cartwheel Baton | ST frame; LQ/RA/EX variants | 1,180 | Balanced escort control rod | Extended form increases bulk |
| JC010 | Breakwater Line Cutter | ST frame; LQ/RA/EX variants | 1,360 | Cuts exposed rescue rope with paid Interact | Not a free attack or perfect wire cutter |
| JC011 | Civic Pulse Cuffs | ST frame; LQ/RA/EX variants | 1,450 | Powered Hold-assist contact tool; no auto restraints | Shock needs service; nonlethal not harmless |
| JC012 | Morrow Gate Spanner | ST frame; LQ/RA/EX variants | 1,950 | Industrial leverage tool for weak doors | Two hands, heavy |
| JC013 | Tidehook Control Fork | ST frame; LQ/RA/EX variants | 2,450 | Two-prong physical grapple staff | Occupies both hands |
| JC014 | Paladin Needle Edge | ST frame; LQ/RA/EX variants | 3,250 | Precision rescue seam cutting | Traceable specialized edge |
| JC015 | Heritage Ceramic Sabre | ST frame; LQ/RA/EX variants | 3,950 | Long reach trained defensive blade | Rarity makes forensic ID easier |
| JC016 | Saint Glass Retrieval Staff | ST frame; LQ/RA/EX variants | 4,650 | Powered balanced restraint staff | Heavy licensing, visible energy cell |

## Gun mods (32)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JM001 | Salt-Glare Polarizer | LQ | 110 | Ignore one -1 sun glare penalty when aimed | Poor in pitch darkness |
| JM002 | Bystander Witness Lens | ST | 420 | Timestamp one short weapon-facing video after paid Interact | Subpoenaable and visible indicator |
| JM003 | Tremor Spotter | RA | 1,350 | +1 one aimed attack per scene from stable cover | Fails while moving; no auto-aim |
| JM004 | Ghostline Analog Reticle | RA | 1,650 | Ignore one -1 local HUD spoofing effect on sight picture | Needs physical zeroing |
| JM005 | Rangefall Glass | ST | 620 | Ignore one -1 adverse rain visibility penalty on clear-line shot | Does not see through heavy fog |
| JM006 | Double-Witness Optic | EX | 4,450 | Signed alternate camera angle for ONE shot/scene | Conflicting perspectives still need proof |
| JM007 | Noctilux Grain Sight | LQ | 180 | Remove -1 dim-light penalty with streetlamps within 15m | Lens blooms near headlights |
| JM008 | Salt-Baffled Crown | ST | 520 | Reduce one -1 salt-induced weapon handling penalty | Must flush after rain |
| JM009 | Dock-Shock Port | ST | 470 | Ignore one -1 kick modifier on an aimed shot | Side blast exposes position |
| JM010 | Shroud of Rain | RA | 1,250 | Reduce visible muzzle flash in heavy rain | Does not silence; maintenance cost |
| JM011 | Breachward Choke | RA | 1,400 | +2 damage to simple door integrity only | Weapon effective range -5m |
| JM012 | Service Quick-Clean | LQ | 170 | After a paid maintenance Interact prevent one wet jam/scene | Consumes replaceable cleaning pad |
| JM013 | Opposed-Tide Stabilizer | EX | 4,200 | Once/fight ignore one -1 recoil penalty on burst fire | Heavy; restricted and still audible |
| JM014 | Harmonic Barrel Collar | RA | 1,550 | Reduce audible mechanical cycling at low rate | No suppression of shot itself |
| JM015 | Rescue-Lanyard Grip | LQ | 85 | +1 one check to prevent weapon dropping over water | Enemy may pull attached line |
| JM016 | Plainclothes Contour | ST | 330 | Ignore one -1 on concealing a compatible compact weapon | No concealment of barrel or serial |
| JM017 | Fingerprint Ledger | RA | 990 | Records signed handover history on one user-initiated transfer | Traceable owner data |
| JM018 | Restraint Keeper | ST | 440 | +1 one resisting-disarm check while protecting captive/scene | Bulky and catches cloth |
| JM019 | Palm-Vibe Buffer | RA | 1,150 | Ignore one -1 tremor penalty on aimed shot/scene | Does not reduce GHOST Strain |
| JM020 | Bonded Steward Grip | EX | 4,150 | +2 one legal firearm retention check/scene | Requires owner calibration and service |
| JM021 | Underbarrel Umbra Lamp | LQ | 210 | Eliminate one -1 darkness penalty at 10m when lit | Visible light betrays position |
| JM022 | Cable-Check Probe | ST | 720 | Paid Interact test accessible cable current safely | Not a remote hack |
| JM023 | Civilian Strobe Guard | RA | 1,590 | Provide bright directional warning before an escort movement | Not stun; also reveals weapon holder |
| JM024 | Hull-Rivet Reader | RA | 1,800 | +1 one Engineering check on exposed door rivets/scene | Needs contact and tools |
| JM025 | Tether Evidence Clasp | EX | 2,800 | Keep one small tagged object tethered to weapon during lawful collection | Handling still paid; can be torn free |
| JM026 | Rain-Tagged Dye Pack | LQ | 140 | Visible dye marks one struck target for later sighted tracking | Distinct forensic lot reveals shooter |
| JM027 | Quiet-Match Batch | ST | 480 | Reduce muzzle flash in wet darkness | Damage -1 vs armored cover |
| JM028 | Safety-Backstop Load | ST | 590 | Reduce one stray-round civilian hazard in soft interior | Damage -1 vs armor |
| JM029 | Sealbreaker Slugs | RA | 1,250 | +2 damage against thin door/lock cover only | Shotgun-compatible and limited stock |
| JM030 | Fiber-Signature Lot | EX | 3,400 | Signed forensic lot allows matching recovered round to stock | Not proof of shooter identity |
| JM031 | Custody Seal Transponder | ST | 720 | Record local seal opening as tamper evidence | Anyone with device can seize log |
| JM032 | Cold-Cycle Controller | RA | 1,950 | Warn of heat build before gun locks up | No extra shots or free maintenance |

## Melee mods (16)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JCM001 | Harbor-Textured Knurl | LQ | 95 | +1 one wet retention check/encounter | Leaves patterned impression |
| JCM002 | Rubber Quiet Sleeve | ST | 380 | Reduce clatter when drawing a closed baton or tool | Wears and may trap moisture |
| JCM003 | Close-Mesh Keeper | RA | 1,050 | +1 one contested disarm resistance per fight | May snag opponent clothing |
| JCM004 | Witness Print Grip | EX | 2,450 | Signed handoff log for a held melee tool | Logs can implicate owner |
| JCM005 | Civic Soft Radius | LQ | 155 | Declare blunt nonlethal strike at -1 raw | Still risks injury |
| JCM006 | Ferrule Door Wedge | ST | 390 | +1 one suitable breach check against weak hinge/scene | Not bonus against body |
| JCM007 | Bridgehook Control Tip | RA | 1,160 | +1 one Hold initiation check if real hooked contact | No automatic restraint |
| JCM008 | Ceramic Strip Head | EX | 2,850 | Ignore one salt corrosion on tool per session | Distinctive scrape residue |
| JCM009 | Rain Guard Insulator | LQ | 185 | Reduce one accidental handshock from wet tool handling | Not safe under immersion |
| JCM010 | Manual Safety Collar | ST | 460 | Reduce one accidental activation during normal handling | Slower access when switched off |
| JCM011 | Blue Line Release Stop | RA | 1,470 | During a voluntary release prevent one snagging complication | Not auto-escape from grapples |
| JCM012 | Medical Contact Limiter | EX | 2,760 | On declared controlled Hold, limit device electrical impulse | Does not guarantee harmless restraint |
| JCM013 | Field Power Checker | ST | 390 | Paid Interact confirms charge remains in powered tool | Requires readable port |
| JCM014 | Saltproof Pack Liner | RA | 1,150 | Ignore one wet-battery malfunction/scene | Recharge after prolonged immersion |
| JCM015 | Civic Attestation Chip | EX | 2,680 | Signed single-session powered usage ledger | Court can obtain records |
| JCM016 | Quiet Feed Cell | RA | 1,580 | Halve audible powerpack hum during inactive carrying | Does not silence strikes |

## Field gear (32)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JG001 | Paper-Hinged Camera | LQ | 145 | One analog still frame with manual date plate | Needs manual custody note |
| JG002 | Acoustic Witness Spool | ST | 720 | Record 90 seconds ambient sound within physical reach | Contaminable by nearby noise |
| JG003 | Rain-Silt Sample Carousel | RA | 1,950 | Collect three isolated drain or soil specimens in sealed compartments | Requires physical sample, not analyzer |
| JG004 | Dual-Custody Field Press | EX | 6,800 | Produce two witnessed tamper-evident case packages on-site | Requires cooperating signers |
| JG005 | Warmfoil Bandage | LQ | 110 | One use protects treated minor wound from cold exposure | Does not heal HP |
| JG006 | Transit Neck Brace | ST | 580 | Secure head and neck during one cautious evacuation | Bulky; trained fitting required |
| JG007 | Compact Stitch Table | RA | 2,550 | +1 one Medicine treatment check with sterile stationary setup | Not usable during Sprint or firefight |
| JG008 | Civic Resuscitation Cart | EX | 9,100 | Portable charged equipment for trained stabilization on site | Cannot revive irreversible death |
| JG009 | Dry-Seal Roll | LQ | 90 | One temporary patch on small pipe leak | Not a breach fix |
| JG010 | Service Lift Clamp | ST | 640 | Secure a 20kg part while working stationary | Requires actual solid anchor |
| JG011 | Joint Resonance Probe | RA | 1,750 | +1 one Engineering check on exposed stressed beam/scene | Needs touch; no X-ray |
| JG012 | Cold-Room Instrument Bench | EX | 7,100 | Stationary precision fitting setup for trained maintenance | Requires power, time and secured workspace |
| JG013 | Analog Port Labeler | LQ | 135 | Mark genuine cable identity across two exposed ends | Cannot access encrypted traffic |
| JG014 | Service-Key Mirror | ST | 970 | Compare one copied public service credential to a local presented token | No bypass of protected reader |
| JG015 | Cage-Loop Evidence Buffer | RA | 3,300 | Isolated one-device capture with origin timestamps | Needs physical port and authority |
| JG016 | Forensic Petition Terminal | EX | 8,700 | Package procedurally valid signed access request with audit trail | Does not grant sealed database access |
| JG017 | Saltcloth Wrap | LQ | 75 | Reduce chill while sheltering a motionless casualty | Soaks through in flood |
| JG018 | Stormline Thermal Poncho | ST | 440 | Ignore one -1 cold distraction while dry and hooded | Obstructs peripheral vision |
| JG019 | Overflow Air Cache | RA | 1,680 | One short breathable-air supply during localized smoke evacuation | Not deep-diving or poison immunity |
| JG020 | Floodwall Survival Cocoon | EX | 4,700 | Two-person emergency weather cocoon while stationary | Cannot function as armor or vehicle |
| JG021 | Seal-Witness Door Strap | LQ | 125 | Show if a normal door was opened during your absence | May be removed or forged |
| JG022 | Threshold Bell Pair | ST | 680 | Two local audible trip chimes with real wire | Not silent, no remote tracking |
| JG023 | Civic Cover Tripod | RA | 2,150 | Deploy anchored light cover for one spot using paid Interact | Cannot be carried as mobile cover |
| JG024 | Evidence Room Airlock Sleeve | EX | 6,350 | Small temporary contamination barrier at a real doorway | Requires space, power and seals |
| JG025 | Neutral-Language Card Set | LQ | 100 | Translated basic consent and safety prompts | Not legal translation |
| JG026 | Witness Comfort Screen | ST | 520 | Portable privacy divider for one interview | Does not block microphones |
| JG027 | Union Mediation Recorder | RA | 2,300 | Two-party signed recording of agreed interview terms | Either signer can decline |
| JG028 | Civic Testimony Pod | EX | 8,100 | Secure in-person interview audio and timestamp custody | Not a truth detector |
| JG029 | Gutterline Sling | LQ | 185 | Carry one small evidence case hands-free while walking | Not safe for Sprint with heavy load |
| JG030 | Seawall Roll-Trolley | ST | 540 | Move one heavy box along continuous flat ground | Cannot climb stairs |
| JG031 | Single-Anchor Descent Rig | RA | 2,450 | Controlled rappel after secured anchor and proper test | Not automatic falling rescue |
| JG032 | Harbor Response Litter | EX | 5,800 | Stabilized wheeled rescue stretcher on paved lanes | Requires an operator; no extra move |

## Armor (12)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JA001 | Sable Thread Underlayer | LQ | 260 | Discreet P1 lining with seams visible on frisk | −1 endurance comfort in long heat |
| JA002 | Sable Thread Quietweave | ST | 950 | P1 lining; ignore one fabric rustle clue/scene | Still visible in close inspection |
| JA003 | Sable Thread Deepseam | RA | 2,850 | P1 lining; reduce one -1 low-profile carry penalty/scene | Needs professional fit; metal scanners find clips |
| JA004 | Sable Thread Memorycut | EX | 8,200 | P1 lining; ignore one textile wear from normal rainfall/session | Seams carry identifying fiber signature |
| JA005 | Civic Shield Vest | LQ | 550 | P1 vest with salvage hard panels | Bulky and easily noticed |
| JA006 | Civic Shield V2 | ST | 1,550 | P2 rigid torso vest | −1 Stealth while worn openly |
| JA007 | Civic Shield Response | RA | 4,200 | P2 vest; ignore one weather wear/session | −1 Stealth, conspicuous credential check |
| JA008 | Civic Shield Custodian | EX | 9,200 | P2 fitted vest; one tamper-evident impact record/session | −1 Stealth; incident evidence can be subpoenaed |
| JA009 | Breakwater Plate Mantle | LQ | 1,050 | P2 salvage shoulders and chest only; coverage not total | −1 Athletics and loud movement |
| JA010 | Breakwater Plate Rig | ST | 2,850 | P3 armored rig when actually covering impact area | −1 Athletics and -1 Stealth; bulky |
| JA011 | Breakwater Flood Response | RA | 6,400 | P3 weather-sealed rig; ignore one salt-related gear wear/session | −1 Athletics, -1 Stealth; cannot swim safely |
| JA012 | Breakwater Evidence Sentinel | EX | 13,500 | P3 heavy rig; one signed impact angle record/session | −1 Athletics, -1 Stealth; restrictive fit and tracking |

## Vehicle mods (10)

| ID | Model | Tier | Credits (ST base where frame) | Signature effect | Tradeoff |
|---|---|---|---:|---|---|
| JVM001 | Turnout Traffic Lidar | ST | 1,850 | +1 one Vehicles check/scene to judge visible parked-lane clearance | No prediction around blind corners |
| JVM002 | Tideclock Flood Gauge | RA | 3,900 | Warn about actual shallow road water depth with installed front probe | Cannot inspect whole street or submerged holes |
| JVM003 | Wet-Lane Torque Bias | ST | 2,400 | +1 one Vehicles check/chase for controlled low-speed wet cornering | Battery service after use |
| JVM004 | Seawall Crawl Gear | EX | 11,500 | Ignore one -1 traction penalty on firm flooded roadway/chase | No deep-water travel; wear and power cost |
| JVM005 | Doorframe Rescue Latch | ST | 1,980 | Safely hold one vehicle side door open during stationary rescue | Does not armor hull or protect when moving |
| JVM006 | Ceramic Splash Panel | RA | 5,200 | Reduce one low-speed light debris hull packet by 1/chase | Not against bullets, heavy impact, or flood pressure |
| JVM007 | Quiet-Talk Partition | ST | 1,250 | Reduce casual overhearing of conversation in stopped sealed car | Does not stop directional microphones |
| JVM008 | Trauma Cabin Restraints | RA | 4,850 | Prevent one jostle-related wound aggravation while properly secured | Needs time, trained fitting and passenger consent |
| JVM009 | Twin-Receipt Dashcam | LQ | 900 | Store one short independent road-facing clip with local timestamp | No automatic verification |
| JVM010 | Sealed Road-Custody Vault | EX | 10,200 | Keep one properly sealed evidence case climate-stable during transit | Physical seizure and owner access remain possible |
