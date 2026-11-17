#!/usr/bin/env python3
"""Port Meridian repository integrity test. No network or third-party modules."""
import json,pathlib,re,sys,collections
root=pathlib.Path(__file__).resolve().parents[1]
fail=[]
def check(cond,message):
 if not cond: fail.append(message)
def j(path):
 try:return json.loads((root/path).read_text(encoding='utf-8'))
 except Exception as e:fail.append(f'{path}: {e}');return []
loc=j('02_WORLD/locations.json');cases=j('07_CASES/case_index.json')
weap=j('04_EQUIPMENT/weapons.json');mods=j('04_EQUIPMENT/attachments.json')
cyber=j('04_EQUIPMENT/cyberware.json');gear=j('04_EQUIPMENT/field_gear.json')
melee=j('04_EQUIPMENT/melee_weapons.json');melee_mods=j('04_EQUIPMENT/melee_attachments.json')
check(len(loc)==88,'Expected 88 locations')
check(len(cases)==50,'Expected 50 cases')
check(len(weap)==28,'Expected 28 weapon frames')
check(len(mods)==47,'Expected 47 attachments')
check(len(cyber)==24,'Expected 24 cyberware variants')
check(len(gear)==32,'Expected 32 field tools')
check(len(melee)==12,'Expected 12 close weapon frames')
check(len(melee_mods)==18,'Expected 18 close weapon attachments')
for items,title in [(loc,'location'),(cases,'case'),(weap,'weapon'),(mods,'mod'),(cyber,'cyberware'),(gear,'gear'),(melee,'melee weapon'),(melee_mods,'close mod')]:
 ids=[x.get('id') for x in items]
 check(len(ids)==len(set(ids)),f'Duplicate {title} IDs')
check(len(set(x.get('name') for x in loc))==len(loc),'Location names not unique')
counts=collections.Counter(x['district'] for x in loc)
check(len(counts)==8 and all(v==11 for v in counts.values()),f'Expected 8 districts, 11 locations each, got {counts}')
caseids=set(x['id'] for x in cases)
locids=set(x['id'] for x in loc)
name_to_loc={x['name']:x for x in loc}
check(caseids==set(f'{i:02d}' for i in range(1,51)),'Missing case IDs')
for c in cases:
 check(len(c.get('clues',[]))>=3,f'Case {c.get("id")} needs >=3 clues')
 check(len(c.get('encounters',[]))>=2,f'Case {c.get("id")} needs 2 encounters')
 check(all(x in caseids for x in c.get('links',[])),f'Case {c.get("id")} has invalid links')
 check(all(x in name_to_loc for x in c.get('sites',[])),f'Case {c.get("id")} has unknown sites')
 check(all(x in locids for x in c.get('site_ids',[])),f'Case {c.get("id")} has unknown site IDs')
 check(all(':' in x for x in c.get('clues',[])),f'Case {c.get("id")} unkeyed clue')
 check(1<=c.get('threat_tier',0)<=4,f'Case {c.get("id")} tier invalid')
files=list((root/'07_CASES/keeper').glob('CASE_*.md'))
check(len(files)==50,f'Expected 50 case documents, found {len(files)}')
for c in cases:
 hits=[f for f in files if f.name.startswith(f'CASE_{c["id"]}_')]
 check(len(hits)==1,f'Case {c["id"]} doc missing/duplicate')
 if hits:
  body=hits[0].read_text(encoding='utf-8')
  for marker in ['## What really happened','## People with independent lives','## Tactical story beats','### Mid-combat revelation','## Pressure clock','## Persistent aftermath']:
   check(marker in body,f'{hits[0].name} missing section {marker}')
  for link in re.findall(r'\]\((CASE_[^)]+\.md)\)',body):
   check((root/'07_CASES/keeper'/link).exists(),f'{hits[0].name} references absent {link}')
for l in loc:
 for c in l.get('case_ids',[]): check(c in caseids,f'Location {l["id"]} invalid case {c}')
 for c in l.get('case_ids',[]):
  if c in caseids:
   target=next(x for x in cases if x['id']==c)
   check(l['name'] in target['sites'],f'Location backlink mismatch {l["id"]} case {c}')
for w in weap:
 check(w['capacity']>0 and w['reload_actions'] in (1,2),f'Weapon {w["id"]} capacity/reload invalid')
 check(0<w['damage']<=9 and w['effective_m']<w['max_m'],f'Weapon {w["id"]} damage/range invalid')
for m in mods:
 check(m['slot'] in {'optic','barrel','grip','under','ammo','internal'},f'Mod {m["id"]} slot invalid')
 check(m['tier'] in {'LQ','ST','RA','EX'},f'Mod {m["id"]} tier invalid')
for w in melee:
 check(w['skill'] in {'Brawling','Blades'},f'Melee {w["id"]} wrong skill')
 check(w['damage'] in range(1,10) and 0<=w['reach_m']<=3,f'Melee {w["id"]} wrong damage/reach')
 check(set(w['allowed_slots']).issubset({'head','grip','safety','power'}),f'Melee {w["id"]} invalid slots')
for m in melee_mods:
 check(m['slot'] in {'head','grip','safety','power'},f'Melee mod {m["id"]} invalid slot')
 check(m['tier'] in {'LQ','ST','RA','EX'},f'Melee mod {m["id"]} invalid tier')
 check(m['cost']>=0,f'Melee mod {m["id"]} negative cost')
check(len(list((root/'02_WORLD/districts').glob('*.md')))==8,'Expected 8 district dossiers')
readme=(root/'README.md').read_text()
for x in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)',readme):
 if x.startswith('http'):continue
 check((root/x).exists(),f'README missing link: {x}')
# Exact distribution 3d6 values 3–18, 216 outcomes; no executable dice state outside tool
outcomes=collections.Counter(a+b+c for a in range(1,7) for b in range(1,7) for c in range(1,7))
check(sum(outcomes.values())==216 and outcomes[10]==27 and outcomes[11]==27,'Incorrect 3d6 distribution')
# v2 editorial and playable-campaign checks
required=[
 'AGENTS.md','RULEBOOK.md','10_TOOLS/rulebook.py','01_RULES/05_TACTICAL_EDGE_CASES.md',
 '01_RULES/04_COMBAT_QUICK_CARD.md','01_RULES/03_COMBAT_FASTFLOW_V3.md',
 '02_WORLD/05_EMERGENT_PERSONHOOD.md','02_WORLD/04_LIVING_CITY_OPERATIONS.md',
 '03_PLAYER/03_QUICKSTART_BUILDS.md','08_KEEPER/03_CONSEQUENCE_ENGINE.md',
 '08_KEEPER/01_LIVING_STORY_AND_ONE_FILE_PROTOCOL.md','10_TOOLS/smoke_test.py',
 '04_EQUIPMENT/02_MELEE_AND_CAPTURE_MODS.md','04_EQUIPMENT/04_VEHICLES_AND_PURSUIT_KITS.md',
 '04_EQUIPMENT/06_LOGAN_NIGHTSHADE_9_SIGNATURE_VEHICLE.md',
 '09_STATE/CURRENT_CAMPAIGN_STATE.md','09_STATE/LOGAN_BROWN_CHARACTER.md',
]
for name in required: check((root/name).is_file(),f'Missing source: {name}')
for c in cases:
 hits=[f for f in files if f.name.startswith(f'CASE_{c["id"]}_')]
 if hits:
  body=hits[0].read_text(encoding='utf-8')
  for section in ['## v2 deep play layer','### Why this can happen in Port Meridian',
                  '### People beyond the case headline','### Tactical escalation and objective clocks',
                  '### A life glimpsed, not a lecture','### Specific consequences to carry forward']:
   check(section in body,f'Case {c["id"]} missing v2: {section}')
  check('tick' in body.lower() or 'round' in body.lower(),f'Case {c["id"]} missing tactical clock')
  check(len(body.split())>=350,f'Case {c["id"]} suspiciously thin')
public=(root/'07_CASES/01_CASE_BOARD_PLAYER.md').read_text()
check('## What really happened' not in public and '## v2 deep play layer' not in public,'Player-facing case board leaks Keeper truth')

# Active campaign: CURRENT_CAMPAIGN_STATE.md is the one live file; everything in 09_STATE/ARCHIVE is history.
hot=(root/'09_STATE/CURRENT_CAMPAIGN_STATE.md').read_text(encoding='utf-8')
check(len(hot)<20000, 'Live state file must stay compact (<20KB), not an accumulating transcript')
check('CURRENT CAMPAIGN STATE' in hot and 'SINGLE-FILE' in hot.upper(), 'Live state file lost its header or single-file contract')
check('not started' not in hot.lower(), 'Stale unstarted-campaign claim in the live state file')
check(not (root/'09_STATE/world_state.json').exists(), 'world_state.json is archived; it must not reappear as a second live tracker')
sheet=(root/'09_STATE/LOGAN_BROWN_CHARACTER.md').read_text(encoding='utf-8')
for part in ['## Attributes','## Skills','## Combat techniques','## Equipment','GF-C13','GF-C10','GF-R10','GF-R11','NOCTURNE-15']:
 check(part in sheet, f'Character sheet missing {part}')
check(len(sheet)<20000, 'Character sheet should stay a compact sheet, not a decision log')
log=root/'09_STATE/ARCHIVE/LOGAN_BROWN_CREATION_LOG_D1-D74.md'
check(log.is_file() and 'Decision 74' in log.read_text(encoding='utf-8'), 'Signed creation log (Decisions 1-74) missing from the archive')
for p in sorted((root/'09_STATE/ARCHIVE').glob('*')):
 if p.suffix=='.json':
  try: json.loads(p.read_text(encoding='utf-8'))
  except Exception as e: fail.append(f'Archive {p.name} is not valid JSON: {e}')
conf=j('08_KEEPER/LIVE_COMPANION_CONFIG.json')
dice=conf.get('dice',{}) if isinstance(conf,dict) else {}
check(dice.get('logan_single_3d6_for_all_attack_actions_in_same_turn') is True, 'Companion lacks one attack roll per Logan turn')
check(dice.get('reuse_first_attack_triplet_for_second_attack_action') is True, 'Companion second-attack reused faces not configured')
check(dice.get('reapply_second_attack_penalty')==-2, 'Companion lost second Attack -2')
check(dice.get('auto_roll') is False and conf.get('user_rolls_all_dice') is True, 'Companion must never roll for the player')
check(conf.get('combat_action_slots')==2 and conf.get('combat_reactions')==1, 'Action economy changed')
check(conf.get('movement',{}).get('costs_action') is False, 'Free normal movement accidentally made a paid action')
check(conf.get('primary_state')=='09_STATE/CURRENT_CAMPAIGN_STATE.md', 'Companion points at the wrong live file')
check('Summon NIGHTSHADE-9' in conf.get('actions',[]) and conf.get('vehicle_summon',{}).get('always_selectable') is True, 'NIGHTSHADE-9 summon must always be selectable')

# Every repository path mentioned in a live source must exist (archives may cite old paths).
path_re=re.compile(r'((?:0\d|1[01])_[A-Z_]+/[A-Za-z0-9_./\-]+\.(?:md|json|py|html))')
for src in list(root.glob('*.md'))+[p for d in sorted(root.glob('[01][0-9]_*')) for p in d.rglob('*') if p.suffix in ('.md','.json')]:
 if 'ARCHIVE' in src.parts or 'dist' in src.parts: continue
 for ref in set(path_re.findall(src.read_text(encoding='utf-8'))):
  ref=ref.rstrip('.')
  if '*' in ref or 'XX' in ref: continue
  check((root/ref).exists(), f'{src.relative_to(root)} points at missing {ref}')

# The rulebook (chapter cards, section numbers, RULEBOOK.md) must match its manifest.
import subprocess
rb=subprocess.run([sys.executable,str(root/'10_TOOLS/rulebook.py'),'--check'],capture_output=True,text=True)
check(rb.returncode==0, 'Rulebook out of date; run python 10_TOOLS/rulebook.py: '+rb.stdout.strip().replace('\n',' | '))

# W17 name and CR-01 are unique to this original setting; no accidental use of another campaign's proper name.
check('Vesper DMR' not in (root/'04_EQUIPMENT/01_WEAPONS_AND_MODS.md').read_text(),'Unwanted gun name overlap')
check('Vesper Hall' not in (root/'02_WORLD/districts/CR_CROWNLINE.md').read_text(),'Unwanted site name overlap')
if fail:
 print('FAIL:',len(fail));print('\n'.join('- '+f for f in fail));sys.exit(1)
print(f'PASS: 8 districts, {len(loc)} locations, {len(cases)} enhanced case dossiers, {len(weap)} ranged frames, {len(melee)} close frames, {len(mods)} ranged mods, {len(melee_mods)} close mods, {len(cyber)} cyberware variants, {len(gear)} tools; 3d6, live state, companion, secrecy and file links verified.')
