# Vehicle registry, pursuit hardware and street consequences

> **CURRENT VEHICLE UPGRADE CANON (Rainwright v33, December 7, 2026):** The legacy 10-kit list below is a historical mechanics reference. The current canonical downloadable v33 Rainwright Atlas/JSON in the Project conversation contains 60 vehicle modifications (52 retained IDs, 33 revised, 19 functionally kept, and 8 new RWVM IDs). For the exact live descriptions, pricing and install limits, use the exported `Johns_Shop_Canon_v33_1323_Items.json`; it is not yet a GitHub file. Drivers and passengers retain two paid actions and one reaction; vehicle modules cannot create flight, teleportation or automatic capture. The actual v33 HTML+JSON files are not stored in this repository. The vehicle chassis, classes, HP, Protection and legal consequences below still apply unless directly superseded by a newer user-approved product ability.


> **CURRENT CANON EQUIPMENT OVERRIDE (December 6, 2026):** This file's specific shop tables, old example prices and some legacy item names are historical when they conflict with the user's approved **1,270-entry Rainwright equipment edition**. Use the current downloadable `Johns_Shop_Complete_CANON_2189.json` / `Port_Meridian_Rainwright_Complete_CANON_Equipment_2189.html` from this Project conversation for live equipment descriptions, costs, signatures and compatibility. Those full artifacts have **not yet been copied to GitHub**. Underlying core combat/chase/installation rules in this reference remain in force unless a newer explicit player-approved exception overrides them. The historic shop tables are preserved for provenance; don't treat them as current stock or prices. W01 Kestrel 9 is 4,250 cr in canon (recoil traversal), and C03 is Civic Shock Knuckles rather than a separate shock baton sale.

> **Live combat adjudication:** Read `01_RULES/COMBAT_FASTFLOW_V3.md` first. Its named-zone E/C/M/F band system and concise turn script govern routine play from Round 7; preserve all listed hard physical limits, underlying gear numbers, checks, conditions and user-approved exceptions.

Port Meridian's automobiles are low, sealed and practical. Polished carbon-composite panels, glass instrumentation, electrochromic windows, near-silent motors, compact hydrogen backup cells and excellent route-assist software coexist with potholes, salt corrosion, intermittent grid access and people priced out of transport. **No flying cars, teleportation, kinetic shields or infinite autonomous combat drones.** All acceleration and roadblocks obey geography. A road vehicle cannot simply drive across flooded Breakwater without a purpose-built chassis.

## Rules of the road

These named vehicles use the vehicle classes, Protection and HP from `01_RULES/SOCIAL_AND_CHASES.md`. Each driver and each passenger still has **exactly two actions on their own turn and one reaction**, and equipment never creates an extra Attack. **Drive** costs one action and requires a Vehicles test when contested (TN12 normal chase, TN14 severe conditions, TN16 under collapsed structures). A driver may attack with their other action, with the normal -2 control check penalty from divided attention. The vehicle's body is not automatic cover if windows are open. Mobility perks below give a **situational +1 or -1** in their stated circumstances only, not free movement bands; the net circumstantial cap stays ±3. A side collision requires a declared Drive action and a dangerous contested Vehicles test, not free ram damage. The Keeper states civilian exposure and escape routes first.

Street ownership is heavily traced. A vehicle produces charging records, paint transfers, glass particulates, traffic-camera frames, license auctions and repair logs. Spoofing one channel does not erase all of them. Corporate roads are privatized, Tidehook access is controlled by unions, and floodgate and tunnel closures create genuine chase geography.

## Twelve vehicle models

| ID | Model | Class / P / HP | Price | Where it belongs | Mechanical trait and drawback |
|---|---|---|---:|---|---|
| V01 | Selden N4 | compact electric / P0 / 18 | 9,500 cr | Ashborough and Graft night taxis | +1 to slip through dense traffic; fragile unarmored body |
| V02 | Harrow Thread | compact electric / P0 / 18 | 12,000 cr | Lantern Mile couriers | +1 to park, hide or maneuver in narrow service lanes; obvious dispatch firmware |
| V03 | Cormorant 6 | compact electric / P0 / 18 | 14,600 cr | Saint Coil home-care fleets | Fold-flat stretcher space; reduction in passenger capacity when fitted |
| V04 | Larkspur Patrol | pursuit sedan / P1 / 22 | 28,000 cr | Citizen Compliance and private retrievers | +1 to highway pursuit driving on dry mapped roads; corporate fleet beacon can be subpoenaed |
| V05 | Dovecote S9 | pursuit sedan / P1 / 22 | 36,000 cr | private security executives | +1 to evade a pursuing sedan on an open road; battery overheats after three chase rounds at redline |
| V06 | Morrow Echo | pursuit sedan / P1 / 22 | 31,500 cr | independent contractors who can afford loans | One equipment trunk and two concealed evidence lockers; locker traceable at inspection |
| V07 | Caldwell Glass | armored city car / P2 / 28 | 75,000 cr | Crownline litigators and district delegates | Strong passenger cover, -1 on tight-lane maneuvering; its route plan is recorded |
| V08 | Bastion Cinder | armored city car / P2 / 28 | 82,000 cr | convoy couriers and pharmaceutical carriers | +1 to keep control when struck by light vehicles; loud wheels and slow acceleration |
| V09 | Handline 14 | utility van / P1 / 26 | 24,000 cr | Tidehook mutual-aid teams | Three stretcher positions or tool bench; -1 on fast U-turns |
| V10 | Heavewheel M2 | utility van / P1 / 26 | 33,000 cr | Breakwater civil repair crews | High-clearance water sealing for shallow flooding; filters need service afterward |
| V11 | Civic Six | security carrier / P3 / 35 | 120,000 cr | crowd-control contractor fleets | Stable breaching platform and seven seated occupants; -1 on narrow streets; high legal heat |
| V12 | Blackwater Parcel | freight barge / P2 / 60 | 260,000 cr | Tidehook container routes and dark cargo | Can transport a secured container through canal routes; very slow turning and port manifests |

Prices are sale prices before taxes and licensing, not recommended starter purchases. Typical detective **hire rates:** compact 60 cr/night, pursuit sedan 210 cr/night plus deposit, van 150 cr/night, armored car 900 cr/night with permits. A cheap ride can be a trap: repossession crews, current warrants, bad insurance and outstanding toll fraud are usable case hooks. Keep the player's starting 4,500-credit personal gear budget separate from any vehicle loan or case-provided transport.

## Ten upgrade packages

Each car has **two modification bays Standard, one Lower Quality, three Rare, four Exquisite**, regardless of size; one upgrade per category (`sensor`, `drive`, `body`, `cabin`, `forensic`), with chassis and local law remaining binding. Package prices don't change by quality. An LQ chassis may fail a stress check even with good parts. Any upgrade requiring electricity needs a powered onboard circuit and a declared maintenance interval.

| ID | Package | Bay | Tier | Cost | Effect / tradeoff |
|---|---|---|---:|---:|---|
| VM01 | Analog Road Spine | sensor | ST | 900 cr | Ignore one map-spoof complication on known streets; no prediction through blocked streets |
| VM02 | Salt-Lens Camera Set | forensic | RA | 3,400 cr | Preserve a road-facing plate-and-impact recording as evidence; disclosure can expose passengers |
| VM03 | Private Toll Scrambler | sensor | RA | 4,500 cr | -1 to casual toll correlation when operating unlawfully; fails against onsite cameras and draws serious legal risk |
| VM04 | Reinforced Fender Cells | body | ST | 1,700 cr | Reduce one low-speed collision's hull damage by 2, once per chase; sacrifices trunk volume |
| VM05 | Low-Noise Motor Kit | drive | RA | 5,800 cr | +1 to approach unnoticed at low speed; no bonus during high-speed pursuit |
| VM06 | Crosswind Traction Mesh | drive | EX | 13,000 cr | Ignore one wet-road -1 penalty per chase; repeated use drains battery and needs service |
| VM07 | Trauma Seat and Seal | cabin | ST | 1,250 cr | One wounded passenger avoids a jolt-imposed deterioration tick when seat is secured; cannot replace treatment |
| VM08 | Civilian-Priority Collision Brake | cabin | RA | 4,100 cr | +1 to a control test intended to avoid striking pedestrians; logs driver's override decisions |
| VM09 | Breakwater Intake Skirt | body | RA | 7,600 cr | Van can ford ankle-to-knee-deep street flooding; never crosses an open canal or submerged car |
| VM10 | Encrypted Evidence Locker | forensic | EX | 11,000 cr | Tamper-evident cold storage for one case evidence kit; one physical key and local code still vulnerable to seizure |

## Pursuit location texture

**Crownline:** private access gates, pristine cameras, silent corporate interceptors. **Tidehook:** crane arms, container turns, tug traffic and union radios. **Saint Coil:** ambulance right-of-way and families crowding the sidewalks. **Lantern Mile:** mirrored traffic tunnels, service alleys and sponsor drone advertising, not a free-standing aerial highway. **The Graft:** repair pits, torn pavement and illicit part warehouses. **Halo Stack:** automated transit priority, private lift towers, rooftop helipads for conventional aircraft. **Ashborough:** cracked municipal streets, markets and ambulance sirens. **Breakwater:** manual floodgate warning lights, rescue ferries, stranded electric vehicles and wet salt flats.

## Scene seed

A witness' van has one minute before a debt-recovery tow truck takes it. The detective can confiscate the vehicle, cut a lawful deal, race the tow truck for a maintenance manifest, or use its cabin to stabilize an injured synthetic. Every solution leaves different legal records. The vehicle is a tool and a clue, never merely a speed statistic.
