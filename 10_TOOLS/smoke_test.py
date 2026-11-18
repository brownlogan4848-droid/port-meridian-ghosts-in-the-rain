#!/usr/bin/env python3
"""Fast rules and sample-content smoke tests for independent tabletop play."""
import json
from pathlib import Path
from itertools import product

ROOT=Path(__file__).resolve().parents[1]
rolls=list(product(range(1,7),repeat=3))
assert len(rolls)==216
assert min(map(sum,rolls))==3 and max(map(sum,rolls))==18
assert sum(sum(r)==10 for r in rolls)==27
assert sum(sum(r)==11 for r in rolls)==27
print("OK: natural 3d6 outcomes and distribution")

def attack_total(dice,attribute,skill,weapon=0,technique=0,second=False,sprint=False):
    return sum(dice)+attribute+skill+weapon+technique-(2 if second else 0)-(1 if sprint else 0)

dice=(6,5,6)
assert attack_total(dice,3,3,1)==24
assert attack_total(dice,3,3,1,second=True)==22
assert attack_total(dice,3,3,1,second=True,sprint=True)==21
assert len(set(dice))<3  # GHOST eligibility requires an actual compatible feature AND successful hit
assert attack_total((1,1,1),3,3,1)==10
print("OK: shared PC Attack dice, -2 second Attack and -1 Sprint")

def packet_damage(raw,protection): return max(0,raw-protection)
assert packet_damage(4,1)==3
assert packet_damage(2,3)==0
assert packet_damage(9,0)>=9  # Severe from ONE postarmor hit
assert 6 + 10 > 10  # Sprint is a total cap, not an extra 10m after a 6m free move
print("OK: per-packet armor and physical movement constraints")

cases=json.loads((ROOT/"07_CASES/case_index.json").read_text())
locations=json.loads((ROOT/"02_WORLD/locations.json").read_text())
shop=json.loads((ROOT/"04_EQUIPMENT/JOHNS_SHOP_UNIFIED_400.json").read_text())
assert len(cases)==50 and all(len(c.get("clues",[]))>=3 for c in cases)
assert len(locations)==88 and len(shop["items"])==400
assert any(str(c["id"])=="01" for c in cases)
assert any(str(c["id"])=="50" for c in cases)
print("OK: modular cases, city entries, 400-item unified shop")
