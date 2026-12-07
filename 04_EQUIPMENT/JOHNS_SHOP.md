# JOHNS' SHOP — CURRENT CANON · December 6, 2026

> **CURRENT MAINTENANCE EXPORT · v26 / Equipment Audit Chunk 1 (December 6, 2026).** The canonical 1,270-product catalog remains the same size and retains all original IDs. The latest downloadable exports in the Project conversation are `Port_Meridian_Rainwright_v26_Chunk1_Equipment.html` and `Johns_Shop_Canon_v26_1270_Items.json`, with `Port_Meridian_Chunk1_Equipment_Audit.md` documenting test results. Chunk 1 synchronizes specialty-ammunition physical stock, magazine/auxiliary chamber loading, paid Reload/Attack tracking, correct Chimera pistol-class fitting, and the Civic 6 starter ammunition ledger. Seven ammo packs gain exact host links; no product price/effect was changed. Both public and encrypted Keeper terminal inventories match. **Those v26 full assets are not in this repository**; its old source tables are historical. Export character and encrypted Keeper backups before replacing the local file; no live campaign session state was changed.


> **v25 verified regression, December 6, 2026:** Downloaded canonical edition `Port_Meridian_Rainwright_Canon_v25_Audited.html` and accompanying `Johns_Shop_Canon_v25_1270_Items.json` are the **current verified exports** in the project conversation. The encrypted Keeper half previously embedded 1,150 outdated listings; v25 rebuilds it from all 1,270 public catalog entries, with the same login/vault format. It also fixes 14 specialist consumable/refill pack quantities, adds their exact host compatibility, corrects Keeper P2 for `JA004`, starter `W03`, pistol-only `RWGM` fit rules and signature tracking. Real Chromium checks passed for public search, gear, map labels, responsive layout, and isolated Keeper functionality. The full v25 HTML/JSON are **not stored in this GitHub repository**. The repo's old 400-entry browser and source tables remain historical, not the active 1,270-product catalog. Export player and encrypted Keeper saves before switching local HTML filenames.


**AUTHORITATIVE EQUIPMENT EDITION: 1,270 distinct products.** This is the latest user-approved Rainwright equipment canon. The earlier 400-item shop and the 1,256-item consolidation note are historical. The final exported files are `Port_Meridian_Rainwright_Complete_CANON_Equipment_2189.html` (complete offline Atlas) and `Johns_Shop_Complete_CANON_2189.json` (identical embedded catalog). These complete downloadable artifacts were created in the Project conversation, **not uploaded into this GitHub repo**. Do not mistake the old 400-entry browser or `JOHNS_SHOP_UNIFIED_400.json` for the current shop; do not regenerate from them.

**Department totals:** Cyberware 244; Firearms 124; Melee 79; Gun mods 183; Melee mods 124; Special Ammunition 55; Field gear 336; Services & Vouchers 17; Armor 56; Vehicle mods 52. **Total 1,270.** No original ID deleted or reassigned.

**Canon passes completed:** The weapon-modification and field-gear expansions (including the 450-credit Phase-Cutter Chip) are active canon. The December 6 full catalog pass reviewed every product for structural completeness, substantially rewrote 63 expensive/weak entries, corrected 21 older entries for pack pricing/mount mapping/missing stock links, and added 14 properly categorized specialist consumables or refills. Historical prices and descriptions are not the current purchase rules. A complete loadout balance simulation has not been performed.

**Earlier approved signature items stay canon:** W01 Kestrel 9 costs 4,250 cr and can ride its recoil up to 3m opposite a fired paid shot once/scene, as previously defined; C10 Glassline Microedge uses Glassfall; JA004 Sable Thread Memorycut gives P2 and an afterimage; VM06 Crosswind has its powered wet-traction/lane-transfer system; NRG188 Quay Driving Simulator grants one real matching +2 Vehicles rehearsal check after training. Character-sheet JA004 armor calculation and the Civic 6 starter kit are synchronized in the exported Atlas.

**Live adjudication:** Combat remains governed by `01_RULES/COMBAT_FASTFLOW_QUICK_CARD.md` and the full v3 rules. All item attacks consume appropriate paid actions and real ammunition. Strain, compatible frames/vehicle bays, paid Interacts, sightlines, Protection, and evidence/legal traces still matter. Browsing gear changes no ownership, HP, credits, scene, stock, or active clock.

**Availability:** the complete product catalog is a market/reference list, not a guarantee Johns personally has every rare item physically in stock. An actual sale, install, or contract needs the player/table's explicit in-world acceptance.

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
