# JOHNS' SHOP — Current canon / December 6, 2026

**CANON OVERRIDE.** The 400-item marketplace and exact-source totals described later in this file are HISTORICAL and superseded by the user's approved Rainwright equipment consolidation. The current equipment canon contains **1,256 unique item IDs**. All earlier IDs remain valid. The canonical export files are `Port_Meridian_Rainwright_CANON_Equipment_2189.html` (standalone offline Atlas with embedded shop) and `Johns_Shop_CANON_Equipment_2189.json` (the matching structured product catalog), created from the user's most recent Rainwright Atlas. These complete files were delivered in the project's conversation and have **not** yet been copied into this GitHub repository. Therefore this markdown note is NOT a replacement for the canonical 1,256-entry data; do not regenerate the shop from the old 400-item indexes.

**Counts:** Cyberware 244; Firearms 124; Melee 79; Gun mods 183; Melee mods 124; Special Ammunition 42; Field gear 335; Services & Vouchers 17; Armor 56; Vehicle mods 52. Total **1,256**.

**Canonical changes:** Weapon modifications (including replacement hardware and reclassified consumable special ammunition) and field gear (including the 450-credit Phase-Cutter Chip) have completed their design passes and are established canon. The Phase-Cutter Chip makes an up-to-3m-diameter, up-to-3m-deep cut in exposed nonliving scenery after one round, with debris and visible traces. Five additional approved changes in the canonical export are:
- `W01 Kestrel 9`: now **4,250 credits**. Its unique powered recoil can move the user up to 3m opposite the firing direction in combat or ordinary exploration (bounded physical line/landing, one use/scene, paid shot and ammo), or shove a struck movable target after TN14 resistance. Both movement and shove cannot trigger on the same shot.
- `C10 Glassline Microedge`: removes unrelated forensic scratch-casting. The powered glass microserration can cut exposed thin nonliving seams and uses a once/scene Glassfall hit to add +1 raw or attempt to unseat vulnerable armor fasteners with a resisted trade of HP damage.
- `JA004 Sable Thread Memorycut`: P2 nonstacking concealed adaptive armor with a short afterimage to confuse visual reacquisition when the user actually moves behind real cover.
- `VM06 Crosswind Traction Mesh`: persistent powered wet/slippery traction assistance and a once/chase controlled lane-transfer maneuver, with optional linked traction assistance to a consenting following vehicle.
- `NRG188 Quay Driving Simulator Credit`: correctly classified under Services & Vouchers, now provides a supervised training session and a single +2 Vehicles rehearsal token on a genuinely matching real chase Drive check within 30 in-world days.

**Character-sheet synchronization:** The canonical HTML also corrects the derived armor table so `JA004` actually contributes **P2**. The ordinary 3,920-credit starter kit now supplies `W03 Civic 6` rather than giving away the premium-priced Kestrel 9; loaded and reserve rounds follow the Civic 6’s actual capacity. Existing character ownership and credits remain untouched.

**Still scheduled for a full design audit:** primary firearm frames, melee frames, special ammunition, cyberware, armor and vehicle upgrades. They remain existing canon, not deleted or automatically overwritten. No equipment purchase or campaign-state change occurs merely by browsing or updating the catalog.

---

## Historical shop specification (retained for provenance; all old totals below are superseded)


**Purpose:** When the player requests "Johns' shop", present one complete, searchable/browsable purchasing interface for **all canonical cyberware, firearm frames, melee weapons, firearm attachments/ammunition modules, and melee attachments**. This file is a shop router/presentation contract, not a separate list of changing prices. Do not replace the canonical equipment files with invented names, stats, locations, stock counts, obligations or discounts.

## Exact catalog inventory sources
- `04_EQUIPMENT/cyberware.json`: 24 retail cyberware models (six families, four grades each). `CYBERWARE_AND_GEAR.md`: installation/Strain and 4-slot capacity rules.
- `04_EQUIPMENT/weapons.json`: 28 firearm frames; standard-quality base prices, chassis damage/accuracy/range/capacity/compatible slots. `WEAPONS_AND_MODS.md`: build/quality/fit/maintenance rules.
- `04_EQUIPMENT/melee_weapons.json`: C02–C12 are 11 purchasable close-combat weapons; C01 Barehanded is a rules reference **not a shop item**. `MELEE_AND_CAPTURE_MODS.md` controls melee quality, damage, slots and powered charge.
- `04_EQUIPMENT/attachments.json`: 47 firearm attachments, ammo modules and internal parts, each with cost/slot/tier/effect/drawback.
- `04_EQUIPMENT/melee_attachments.json`: 18 melee weapon modifications, each with cost/slot/tier/effect/tradeoff.
**Total: 128 sale catalog entries** (24+28+11+47+18), plus weapon quality variants.

**Player-requested reskin, consistent stats:** The user previously chose to turn the **C03 Civic Shock Baton** into **Civic Shock Knuckles / Shock Brass Knuckles** while retaining its exact mechanics and 680-credit Standard price (Brawling, raw damage 3, accuracy +0, reach 1m, powered compliance/nonlethal mode possible but not harmless, same listed compatible attachment families). Display the knuckle variant in Johns' player-facing shop, with `C03` ID. The older JSON/markdown still use the base-frame baton name, so never sell an extra separate baton copy from this reskin or change reach/stats.


## Rain Market expansion — 2189 (canonical, active for browsing)

The player explicitly authorized an **out-of-game expansion**. Read `04_EQUIPMENT/JOHNS_SHOP_EXPANSION_2189.json` and `04_EQUIPMENT/JOHNS_SHOP_EXPANSION_2189.md`. They add **174** new non-duplicate listings: 32 Cyberware, 24 Firearms, 16 Melee, 32 Gun mods, 16 Melee mods, 32 Field gear, 12 Armor, 10 Vehicle mods. These new IDs are **new canonical purchasable/sourcable equipment definitions**, not free gifts or already-physically-stocked goods.

Also display the **32 existing** `04_EQUIPMENT/field_gear.json` entries and **10 existing vehicle modification packages** (`VM01`–`VM10`) from `04_EQUIPMENT/VEHICLES_AND_PURSUIT_KITS.md`; the original shop omitted them. **Full unified catalog = 128 original base items + 32 original field items + 10 original vehicle mods + 174 first-wave items + 56 Blackglass signature weapons = 400 unique items**, excluding quality variants and whole vehicle sales. Never show C01 Barehanded as a sold item or duplicate C03 Civic Shock Knuckles as separate baton stock.

**When showing Johns' shop, the complete expanded stock search is the default.** Offer categories Cyberware, Firearms, Melee, Gun mods, Melee mods, Field gear, Armor, Vehicle mods, rarity LQ/ST/RA/EX and a search-by-name/playstyle filter. Keep existing quality multipliers on new frames but not fixed-tier other goods, affordability from LIVE balance, and quote availability separately. For safety/fairness, preserve the existing stat caps, armor nonstacking, implant slots, vehicle bay constraints, existing GHOST and NOCTURNE uniqueness, and no free actions. 

## Blackglass arsenal — 56 specialized weapons, fixed rarity

Read `04_EQUIPMENT/JOHNS_BLACKGLASS_ARSENAL_2189.json` for 32 new signature firearms (including specialist launchers) and 24 new signature melee weapons, with **8 firearms and 6 melee weapons at EACH rarity LQ/ST/RA/EX**. Companion rules/examples: `04_EQUIPMENT/JOHNS_BLACKGLASS_ARSENAL_2189.md`. New IDs `JSW001–JSW032` and `JSC001–JSC024`. All 56 have unique names, listed raw damage, accuracy, effective/max range or melee reach, capacities, skills, reload times, a bounded special trait, an explicit disadvantage, and compatible mod families.

**Important difference from standard modular base frames:** these 56 `Blackglass` signature frames have a **fixed supplied rarity and final listed price**, so DO NOT apply rarity cost multipliers to them a second time. Their fixed tier still determines attachment slot count (LQ 1, ST 2, RA 3, EX 4). In contrast, the original 28 firearms, 11 melee frames, and first-wave 24 firearms/16 melee frames DO use the standard ×0.5/1/2.5/6 quality multipliers. All other new and old cyberware/gear/mods/armor/vehicle bay modules have a fixed price. `Netglass Restraint 4` uses a genuinely resisted, physical tether on successful paid Attack with forfeit of damage, not an automatic capture.

**Total expanded shop coverage: 400 distinct listings** including these Blackglass weapons, first-wave 174 expansion, and all earlier catalog/field/vehicle-mod entries. Weapons of every tier stay bounded by attack/reaction limits, damage/accuracy cap, GHOST restrictions, actual line of sight, ammunition, physical cover and proper reload. Scarce EX gear is never guaranteed to be on Johns' shelf; Johns may quote sources and lead time rather than immediate sale.


## Complete interactive offline storefront

The **working 400-item marketplace** is saved as `04_EQUIPMENT/JOHNS_SHOP_BROWSER_2189.html`. It is a self-contained HTML application (no external data requests) built from the exact canonical source lists and unified 400-item index `JOHNS_SHOP_UNIFIED_400.json`. It includes all entries (not a sample), search by name/effect/ID, departments, rarity, frame quality multipliers, price and playstyle filtering, sorting, detailed item rules and compatibility, affordability from the 263-credit snapshot, and a non-binding quote queue that prepares text to copy into chat. **No sale or story progress can happen from the browser.** Save/open the HTML locally from the authenticated private GitHub repository. If later live credits change, regenerate or rebind the snapshot rather than treating the static 263 as live. This is an equipment reference, not a campaign-state save.

## Shop procedure
1. **Browse**: provide categories, text search, quality selection for weapon frames, item detail with exact stat and drawbacks, relevant compatible slot family, cost and affordability. Browsing is OOG and **does not advance the in-world scene/time, the current combat action budget, city clocks, credits or stock**. Link/cite canonical data when convenient.
2. **Stock**: the complete market catalog is what Johns can discuss, quote and attempt to source, not 128 guaranteed physically present items. His current-on-shelf stock, availability, lead times, illegal supply, install fees and local shop location have **not been established**; establish through grounded play. Johns is an independent arms-dealer and a player character's genuine friend, not an endless vending machine.
3. **Weapon quality prices**: Standard = catalog base, LQ ×0.5, Rare ×2.5, EX ×6 (for close and ballistic frames). Frame attachment slot limits LQ1/ST2/RA3/EX4; compatible slot types and one part per family, internal only on permitted RA/EX frames. Attachment prices are fixed listed costs. Weapon bonuses/armor bypass/damage caps from source apply. Parts/fit, ammo, labor, and licenses may add real cost. No free mods, GHOST power or special one-off NOCTURNE clones.
4. **Cyberware:** market models use listed costs and compatibility rules; four normal implant slots are available by default, and a rare bespoke two-slot GHOST system is not ordinary purchasable stock.
5. **Quote/offer:** Johns may quote prices and constraints without spending money, moving a party or creating a contract. A transaction needs explicit player acceptance at that table.
6. **Credits:** Use a table's own party or character records for available funds. The catalog does not assign an opening credit balance or imply an active purchase.

**Narrative style:** Johns is an autonomous shopkeeper with inventory, suppliers and relationships established in play. Browsing out of game causes no scene, cost, reveal or passage of time.
