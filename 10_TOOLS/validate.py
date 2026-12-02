#!/usr/bin/env python3
"""Port Meridian sourcebook structural checks, independent of any live campaign."""
from __future__ import annotations
import json
from pathlib import Path
from collections import Counter
from itertools import product

ROOT=Path(__file__).resolve().parents[1]
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
def read_json(path):
    try: return json.loads((ROOT/path).read_text(encoding="utf-8"))
    except (OSError,ValueError) as e:
        errors.append(f"{path}: {e}")
        return None

required=[
    "README.md","AGENTS.md","00_START_HERE/KEEPER_FAST_INDEX.md",
    "01_RULES/CORE_3D6.md","01_RULES/COMBAT_FASTFLOW_QUICK_CARD.md",
    "01_RULES/COMBAT_FASTFLOW_V3.md","02_WORLD/CITY_BIBLE.md",
    "02_WORLD/TAS_AND_2169_MACHINE_WAR_KEEPER.md",
    "02_WORLD/GLOBAL_MACHINE_WAR_AND_BEYOND_WALL_KEEPER.md",
    "03_PLAYER/CHARACTER_CREATION.md","04_EQUIPMENT/JOHNS_SHOP.md",
    "04_EQUIPMENT/JOHNS_SHOP_BROWSER_2189.html",
    "04_EQUIPMENT/NIGHTSHADE_9_CUSTOM_VEHICLE.md",
    "04_EQUIPMENT/NOCTURNE_15_BESPOKE_PISTOL.md",
    "05_CHARACTERS/RECURRING_CAST.md","05_CHARACTERS/NELL_NPC.md",
    "06_FACTIONS/FACTION_BIBLE.md","07_CASES/keeper/A01_GLASS_CRADLE.md",
    "08_KEEPER/CAMPAIGN_OPERATIONS.md",
    "08_KEEPER/PHENOMS_BLACK_REQUISITION.md",
    "08_KEEPER/STARTING_SITUATIONS.md",
    "09_SESSION_TEMPLATES/SESSION_LOG_TEMPLATE.md",
]
required+=[
    "02_WORLD/map/PORT_MERIDIAN_CITY_ATLAS_V1.jpg","02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json",
    "02_WORLD/map/ROADS_BRIDGES_AND_STREETS_2189.md","02_WORLD/map/PORT_MERIDIAN_INTERACTIVE_MAP.html",
]
for f in required: check((ROOT/f).is_file(),f"Missing required source: {f}")

district_files=list((ROOT/"02_WORLD/districts").glob("*.md"))
check(len(district_files)==8,f"Expected eight district chapters, got {len(district_files)}")

case_index=read_json("07_CASES/case_index.json")
if isinstance(case_index,list):
    check(len(case_index)==50,f"Expected 50 case index entries, got {len(case_index)}")
    ids=[str(i.get("id","")) for i in case_index]
    check(ids==[f"{x:02d}" for x in range(1,51)],"Index case IDs 01–50 out of sequence")
    for item in case_index:
        no=str(item.get("id",""))
        check(bool(item.get("title")) and bool(item.get("hook")) and bool(item.get("truth")),f"Case {no}: missing playable core")
        check(len(item.get("clues",[]))>=3,f"Case {no}: fewer than three clue paths")
        found=list((ROOT/"07_CASES/keeper").glob(f"CASE_{no}_*.md"))
        check(len(found)==1,f"Case {no}: expected exactly one Keeper dossier, got {len(found)}")
else: check(False,"Case index must be a JSON array")

locations=read_json("02_WORLD/locations.json")
if isinstance(locations,list):
    check(len(locations)==88,f"Expected 88 keyed street locations, got {len(locations)}")
    ids=[x.get("id") for x in locations]
    check(len(set(ids))==len(ids),"Duplicate city location ID")
else: check(False,"Locations must be a JSON array")

catalog=read_json("04_EQUIPMENT/JOHNS_SHOP_UNIFIED_400.json")
if isinstance(catalog,dict):
    items=catalog.get("items",[])
    check(len(items)==400,f"Expected 400 unified shop items, got {len(items)}")
    ids=[x[0] for x in items if isinstance(x,list) and len(x)>=7]
    check(len(ids)==len(items),"Malformed shop item (expected item array with >=7 columns)")
    check(len(set(ids))==len(ids),"Duplicate shop item IDs")
    check(all(isinstance(x[4],(int,float)) and x[4]>=0 for x in items if isinstance(x,list) and len(x)>=7),"Shop item has invalid base price")
    counts=Counter(x[2] for x in items if isinstance(x,list) and len(x)>=7)
    check(sum(catalog.get("counts",{}).values())==400,"Shop department counts do not total 400")
    check(dict(counts)==catalog.get("counts",{}),"Shop department counts mismatch item rows")
else: check(False,"Unified shop catalog must be a JSON object")

# Map network: names, geometry, references to the 88 locations, and generated files in sync.
import importlib.util
_spec=importlib.util.spec_from_file_location("map_tools",ROOT/"10_TOOLS/map_tools.py")
map_tools=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(map_tools)
if (ROOT/"02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json").is_file():
    try:
        _net=map_tools.load()
        errors.extend(map_tools.check(_net)+map_tools.drift(_net))
    except (OSError,ValueError,KeyError) as e: errors.append(f"map network: {e}")

for f in ("weapons","attachments","cyberware","field_gear","melee_weapons","melee_attachments"):
    data=read_json(f"04_EQUIPMENT/{f}.json")
    check(isinstance(data,list),f"{f} must be an item array")

for f in ("01_RULES/ANNA_REMOTE_CASEWORK.json",):
    check(read_json(f) is not None,f"Invalid {f}")
check(len(list(product(range(1,7),repeat=3)))==216,"Invalid 3d6 outcome space")

# The rebuilt sourcebook must not silently depend on a removed solo-campaign save.
for obsolete in ("09_STATE/CURRENT_CAMPAIGN_STATE.md","09_STATE/world_state.json",
                 "08_KEEPER/LIVING_STORY_AND_ONE_FILE_PROTOCOL.md",
                 "08_KEEPER/LIVE_COMPANION_CONFIG.json",
                 "08_KEEPER/LOGAN_BROWN_ORIGIN_LOCK_D61.md"):
    check(not (ROOT/obsolete).exists(),f"Obsolete live-campaign file still present: {obsolete}")
banned=("Logan Brown","CURRENT_CAMPAIGN_STATE.md","09_STATE/world_state.json",
        "LIVING_STORY_AND_ONE_FILE_PROTOCOL.md","LOGAN_NOCTURNE_15_SIGNATURE_PISTOL.md",
        "LOGAN_NIGHTSHADE_9_SIGNATURE_VEHICLE.md","LIVE_COMPANION_CONFIG.json")
for path in ROOT.rglob("*"):
    if not path.is_file() or path.suffix not in (".md",".html",".json"): continue
    text=path.read_text(encoding="utf-8")
    for token in banned:
        if token in text:
            # Filenames inside this validator can intentionally mention deprecated paths.
            errors.append(f"Obsolete reference {token!r} in {path.relative_to(ROOT)}") if path.name!="validate.py" else None

if errors:
    print("FAILED: "+str(len(errors))+" structural issue(s)")
    for issue in errors: print(" -",issue)
    raise SystemExit(1)
print(f"OK: {len(district_files)} districts, {len(locations or [])} locations, {len(case_index or [])} cases, {len((catalog or {}).get('items',[]))} catalog items")
print("OK: sourcebook routes and no live-session dependencies")
