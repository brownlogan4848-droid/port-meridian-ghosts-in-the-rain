#!/usr/bin/env python3
"""Port Meridian repository integrity test. No network or third-party modules.\nSigned starting-sheet invariants apply only before play; earned campaign changes are legal.\n"""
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
 '00_START_HERE/KEEPER_FAST_INDEX.md','01_RULES/TACTICAL_EDGE_CASES.md',
 '02_WORLD/EMERGENT_PERSONHOOD.md','02_WORLD/LIVING_CITY_OPERATIONS.md',
 '03_PLAYER/QUICKSTART_BUILDS.md','08_KEEPER/CONSEQUENCE_ENGINE.md',
 '08_KEEPER/SCENE_PACK_01_HARBOR_NINE.md','10_TOOLS/smoke_test.py',
 '04_EQUIPMENT/MELEE_AND_CAPTURE_MODS.md','04_EQUIPMENT/VEHICLES_AND_PURSUIT_KITS.md',
 '00_START_HERE/AUDIT_AND_READINESS.md',
]
for name in required: check((root/name).is_file(),f'Missing v2 source: {name}')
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
public=(root/'07_CASES/CASE_BOARD_PLAYER.md').read_text()
check('## What really happened' not in public and '## v2 deep play layer' not in public,'Player-facing case board leaks Keeper truth')
state=j('09_STATE/world_state.json')
check(isinstance(state,dict) and state.get('reference_version')=='2.0','State version mismatch')
pc=state.get('primary_pc',{}) if isinstance(state,dict) else {}
check(isinstance(pc,dict) and (pc.get('name') is None or isinstance(pc.get('name'),str)), 'Character name must be a string or unassigned')
if state.get('campaign_status') == 'not_started':
 check(not state.get('session_events'), 'No session events should exist before play')
 check(pc.get('recorded_age') is None or (isinstance(pc.get('recorded_age'),int) and 18 <= pc['recorded_age'] <= 100), 'PC official age invalid')
 check(pc.get('height') is None or isinstance(pc.get('height'),str), 'PC height invalid')
 if pc.get('name') == 'Logan Brown':
  check(pc.get('recorded_age') == 27 and pc.get('physique') == 'lean and wiry' and pc.get('height') == '5\'11"' and pc.get('hair_color') == 'blond' and pc.get('hairstyle') == 'medium-length and swept back with natural layers and loose strands' and pc.get('eye_color') == 'amber', 'Logan Brown confirmed identity values out of sync')
  check((root/'09_STATE/LOGAN_BROWN_CHARACTER.md').is_file(), 'Missing active character ledger')
  if pc.get('character_creation_last_confirmed_decision',0) >= 22:
   ledger=(root/'09_STATE/LOGAN_BROWN_CHARACTER.md').read_text(encoding='utf-8')
   state_note=(root/'09_STATE/CURRENT_CAMPAIGN_STATE.md').read_text(encoding='utf-8')
   check(pc.get('background_name')=='GHOST', 'Logan GHOST background missing from JSON state')
   check(pc.get('background',{}).get('recruited_at_recorded_age')==17, 'Logan GHOST recruitment age mismatch')
   check(pc.get('background',{}).get('release_timeline','').startswith('unknown'), 'Do not invent Logan release date')
   check(pc.get('career_motivation',{}).get('primary')=='Searching for GHOST', 'Logan motivation missing')
   check(pc.get('facial_hair')=='clean-shaven' and pc.get('complexion','').startswith('light;'), 'Logan facial/skin details missing')
   check(pc.get('home_district') is None or pc['home_district'] in set(counts), 'Logan home district not canonical')
   check('Decision 22' in ledger and 'GHOST' in ledger and 'GHOST' in state_note, 'Character file, campaign summary out of sync')
if state.get('campaign_status') == 'not_started':
 check(all(x.get('status')=='unknown' for x in state.get('case_status',{}).values()),'A case was marked discovered before play')
 check(state.get('synthetic_personhood_observations')==[],'Pre-session personhood observations should be empty')
 check(state.get('in_world_datetime') is None, 'In-world time advanced before campaign start')
 check(not state.get('active_scene_clocks'), 'Scene clock active before campaign start')

check(len(state.get('district_heat',{}))==8,'State must track eight districts')
# Finalized Logan creation baseline, enforced BEFORE first in-world start only.
# Once play begins, HP, ammo, credits, wounds, cases, evidence and clocks may legitimately change.
if state.get('campaign_status') == 'not_started' and pc.get('name') == 'Logan Brown' and pc.get('character_creation_complete'):
 check(pc.get('character_creation_stage')==9, 'Logan final stage must be 9')
 check(pc.get('character_creation_last_confirmed_decision')==74, 'Signed Logan must preserve D1-D74')
 check(pc.get('case_board_status')=='SIGNED_CHARACTER_CREATION_COMPLETE_AWAITING_EXPLICIT_CAMPAIGN_START', 'Final approved case board is not signed')
 approval=pc.get('final_character_review_approval',{})
 check(approval.get('approved') and approval.get('case_board_signed') and not approval.get('campaign_start_authorized'), 'Signed review must not start campaign')
 check(pc.get('origin')=='SYNTHETIC' and pc.get('origin_truth_locked') and not pc.get('origin_revealed_to_character'), 'D61 origin fixed but not yet known to Logan')
 lock=pc.get('weapon_provenance_lock_D73',{})
 check(lock.get('decision')==73 and 'created him' in lock.get('objective_truth',''), 'D73 NOCTURNE-15 manufacture-time provenance lost')
 evidence=pc.get('starting_evidence_status',{})
 check(evidence.get('personal_artifact',{}).get('id')=='LOGAN-NOCTURNE-15-UNIQUE' and evidence.get('active_case_evidence_count')==0, 'D72/D73 one existing weapon as artifact, not case evidence')
 check(pc.get('opening_case_board_decision',{}).get('choice')=='C', 'D74 personal note decision changed')
 check(pc.get('equipment_credits_remaining')==275 and pc.get('equipment_credits_spent')==4225, 'Starting equipment accounting changed after signoff')
 check(pc.get('combat_actions_per_turn')==2 and pc.get('combat_reactions_per_round')==1, 'Action economy changed')
 check(pc.get('hp')==16 and not pc.get('wounds') and pc.get('stress')==0 and pc.get('strain')==0, 'PC health/resources changed before play')
 check(pc.get('defense')==17 and pc.get('guard')==9 and pc.get('total_armor_protection')==1, 'PC derived defense/protection changed')
 check(pc.get('skill_ranks_spent')==22 and pc.get('skill_ranks_remaining')==0, 'Final trained skills changed')
 check(len(pc.get('noncombat_abilities_selected',[]))==2, 'Noncombat ability slots incorrect')
 tech=pc.get('combat_techniques_detail',{})
 check(len(tech.get('close',[]))==2 and len(tech.get('ranged',[]))==2, 'Close/ranged combat loadout incorrect')
 ghost=pc.get('installed_cyberware',[{}])[0]
 strike=ghost.get('signature_ability',{})
 check(ghost.get('tier')=='EX' and pc.get('implant_slots_occupied')==2, 'EX GHOST implant or slots changed')
 check(strike.get('mechanically_enabled_for_play') is True and strike.get('co_resolves_with_one_equipped_technique') is True and strike.get('strain_cost')==1, 'GHOST Reflex Twin-Strike not ready with exact rules')
 guns=[x for x in pc.get('inventory',[]) if x.get('id')=='LOGAN-NOCTURNE-15-UNIQUE']
 gun=pc.get('primary_firearm_selected',{})
 check(len(guns)==1 and len(pc.get('inventory',[]))==6, 'Weapon duplicated or equipment count changed')
 check(gun.get('id')=='LOGAN-NOCTURNE-15-UNIQUE' and gun.get('base_damage')==4 and gun.get('base_accuracy')==1, 'NOCTURNE-15 signature stats changed')
 check(gun.get('rounds_loaded')==15 and gun.get('reserve_rounds_in_spare_magazines')==45 and not gun.get('attachments_installed'), 'NOCTURNE-15 initial ammo/attachments changed')
 check(pc.get('residence_ownership',{}).get('financing_status')=='PROTECTED_UNKNOWN', 'Slateglass financing prematurely resolved')
 check(pc.get('historical_medical_records',{}).get('status')=='PROTECTED_UNKNOWN', 'Medical record secrecy prematurely resolved')
 check(pc.get('personal_nonproperty_obligations',{}).get('choice')=='A', 'Known personal debts invented')

# Active campaign: handoff is sole live source; JSON plus archived events are frozen historical integrity checks.
# Never compare a NEW handoff scene/round or resource total against historical snapshot current_scene.
if state.get('campaign_status') == 'active':
 check((root/'AGENTS.md').is_file(), 'Missing AGENTS.md root AI routing instructions')
 hot_file=root/'09_STATE/CURRENT_CAMPAIGN_STATE.md'
 hot=hot_file.read_text(encoding='utf-8') if hot_file.is_file() else ''
 check(len(hot)<20000, 'Active handoff must remain compact (<20KB), not an accumulating transcript')
 current=state.get('current_scene') or {}
 scene_id=current.get('scene_id')
 check(isinstance(scene_id,str) and bool(scene_id), 'Active scene_id missing')
 check('CURRENT CAMPAIGN STATE' in hot and 'SINGLE-FILE' in hot.upper(), 'Sole active handoff contract missing')
  check(state.get('live_state_migration',{}).get('status')=='FROZEN_HISTORICAL_SNAPSHOT_NOT_LIVE', 'Historical JSON snapshot lacks freeze marker')
  check(state.get('live_state_migration',{}).get('authoritative_live_file')=='09_STATE/CURRENT_CAMPAIGN_STATE.md', 'Sole active authority metadata mismatch')
 check(current.get('time_local')==state.get('in_world_datetime'), 'Current scene time differs from world timestamp')
 check(current.get('combat_active') is True or isinstance(current.get('combat_active'),bool), 'Combat active flag absent/invalid')
 check(current.get('combat_state',{}).get('current_actor') is not None or not current.get('combat_active'), 'Active combat actor missing')
 check('not started' not in hot.lower(), 'Stale unstarted-campaign assertion leaked into active handoff')
 check(pc.get('name')=='Logan Brown' and pc.get('character_creation_last_confirmed_decision')==74, 'Approved creation decisions absent in active campaign')
 check(pc.get('combat_actions_per_turn')==2 and pc.get('combat_reactions_per_round')==1, 'Active PC action/reaction economy invalid')
 check(pc.get('origin_truth_locked') and pc.get('origin')=='SYNTHETIC', 'D61 immutable origin changed')
 check(isinstance(pc.get('origin_revealed_to_character'),bool), 'Origin knowledge flag must be explicit true/false; a legitimately earned future reveal is allowed')
 hp=pc.get('hp',0)
 check(isinstance(hp,int) and 0<=hp<=pc.get('health_max',16), 'Active Logan HP outside earned current health maximum')
 check(isinstance(pc.get('stress'),int) and 0<=pc.get('stress')<=6, 'Active Stress outside 0–6')
 check(isinstance(pc.get('strain'),int) and 0<=pc.get('strain')<=6, 'Active Strain outside 0–6')
 guns=[x for x in pc.get('inventory',[]) if x.get('id')=='LOGAN-NOCTURNE-15-UNIQUE']
 check(len(guns)==1, 'Active state lacks exactly one NOCTURNE-15')
 if guns:
  check(0<=guns[0].get('rounds_loaded',-1)<=15, 'Current pistol load outside magazine capacity')
  check(0<=guns[0].get('reserve_rounds_in_spare_magazines',-1), 'Negative spare ammo')
 conf=j('08_KEEPER/LIVE_COMPANION_CONFIG.json')
 check(conf.get('dice',{}).get('logan_single_3d6_for_all_attack_actions_in_same_turn') is True,
       'Companion lacks one attack roll per Logan turn')
 check(conf.get('dice',{}).get('reuse_first_attack_triplet_for_second_attack_action') is True,
       'Companion second-attack reused faces not configured')
 check(conf.get('dice',{}).get('reapply_second_attack_penalty')==-2,
       'Companion lost second Attack -2')
 check(conf.get('movement',{}).get('costs_action') is False,
       'Free normal movement accidentally made a paid action')
 if current.get('combat_active'):
  cs=current.get('combat_state',{})
  check(cs.get('single_3d6_per_Logan_turn',{}).get('enabled') is True,
        'Active combat lacks player-approved shared-attack-roll policy')
  check(isinstance(cs.get('round'),int) and cs['round']>=1, 'Active combat round invalid')
 # Live structured event tail only; archived records must be byte-for-byte preserved before rollover.
 hist=state.get('session_event_history')
 if hist:
  archive_total=0
  for item in hist.get('archive_files',[]):
   path=item.get('path','')
   check(bool(path) and (root/path).is_file(),f'Archived event source missing: {path}')
   if path and (root/path).is_file():
    payload=j(path)
    records=payload.get('source_events',[]) if isinstance(payload,dict) else []
    check(len(records)==item.get('count'),f'Archived event count mismatch in {path}')
    check(records[0].get('scene_id')==item.get('from_scene') if records else False, f'Bad archive start {path}')
    check(records[-1].get('scene_id')==item.get('through_scene') if records else False, f'Bad archive end {path}')
    archive_total+=len(records)
  tail=state.get('session_events',[])
  check(archive_total==hist.get('archived_event_count'), 'Archive record count diverges from pointer index')
  check(len(tail)+archive_total==hist.get('total_events_preserved'), 'Live+archived event total diverges')
  check(not tail or tail[-1].get('scene_id')==scene_id, 'Frozen historical tail must align with frozen snapshot scene')
  check(len(tail)<=12, 'Live event tail should be rotated at 12 records for fast lookups')
  for source in [hist.get('history_handoff_archive'),hist.get('previous_scene_snapshot')]:
   if source: check((root/source).is_file(),f'Historical source missing: {source}')

# W17 name and CR-01 are unique to this original setting; no accidental use of another campaign's proper name.
check('Vesper DMR' not in (root/'04_EQUIPMENT/WEAPONS_AND_MODS.md').read_text(),'Unwanted gun name overlap')
check('Vesper Hall' not in (root/'02_WORLD/districts/CR_CROWNLINE.md').read_text(),'Unwanted site name overlap')
if fail:
 print('FAIL:',len(fail));print('\n'.join('- '+f for f in fail));sys.exit(1)
print(f'PASS v2: 8 districts, {len(loc)} locations, {len(cases)} enhanced case dossiers, {len(weap)} ranged frames, {len(melee)} close frames, {len(mods)} ranged mods, {len(melee_mods)} close mods, {len(cyber)} cyberware variants, {len(gear)} tools; 3d6, state, secrecy and links verified.')
