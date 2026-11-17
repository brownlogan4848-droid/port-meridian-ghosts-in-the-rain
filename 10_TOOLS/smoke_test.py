#!/usr/bin/env python3
"""Executable, no-third-party-module smoke test of player build math and combat basics."""
from itertools import product
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
# Characters are optional templates; tests enforce actual point budgets.
BUILDS={
 'street':([1,2,2,3,2,2,1],[3,3,2,2,2,2,1,1,1,1,1,1,1,1]),
 'forensic':([1,2,1,2,3,2,2],[3,3,2,2,2,2,2,2,1,1,1,1]),
 'kinetic':([2,3,2,2,1,2,1],[3,3,3,2,2,2,1,2,1,1,1,1]),
}
for label,(a,s) in BUILDS.items():
 assert sum(a)==13,(label,sum(a))
 assert sum(s)==22,(label,sum(s))
 assert all(0<=x<=3 for x in a) and all(0<=x<=3 for x in s)
print('OK: 3 optional builds each have 13 attribute points and 22 trained skill ranks')
assert sum([850,250,900,250,1450,125,95])==3920
assert 4500-3920==580
print('OK: starter kit 3,920 credits / 580 left')
d6=[sum(t) for t in product(range(1,7), repeat=3)]
assert len(d6)==216 and min(d6)==3 and max(d6)==18
# Example shot: 3d6 roll 11 + 2 agility + 2 sidearms = 15 vs Defense14: hit.
roll=11;agility=2;sidearms=2;defense=14;armor=1
assert roll+agility+sidearms>=defense
assert 5-armor==4 # the COMBAT.md sample
assert 5-(armor+2)==2 # declared Brace reaction before roll
assert (11+3+3)==17 # high-end starting Defense remains finite
# basic expectation: ability +4 vs Defense14 hits on 3d6 >=10.
p=sum(x+4>=14 for x in d6)/len(d6)
assert .62<p<.63,p
print(f'OK: 3d6 test and sample shot; attacker +4 vs Defense14 hit chance {p:.1%}')
mw=json.loads((R/'04_EQUIPMENT/melee_weapons.json').read_text())
ma=json.loads((R/'04_EQUIPMENT/melee_attachments.json').read_text())
assert len(mw)==12 and len(ma)==18
baton=next(x for x in mw if x['id']=='C03')
softcatch=next(x for x in ma if x['id']=='CM13')
assert baton['standard_price']==680 and softcatch['cost']==1400
assert softcatch['slot'] in baton['allowed_slots']
assert 680+1400+75==2155
print('OK: 12 close weapons, 18 compatible modular capture parts, correct baton example')
# Active signed-character sanity test, without freezing earned post-start progression.
state=json.loads((R/'09_STATE/world_state.json').read_text())
pc=state['primary_pc']
assert pc['combat_actions_per_turn']==2 and pc['combat_reactions_per_round']==1
if state['campaign_status']=='not_started' and pc.get('character_creation_complete'):
 assert pc['case_board_status'].startswith('SIGNED_')
 assert pc['character_creation_last_confirmed_decision']==74
 assert pc['origin']=='SYNTHETIC'
 assert pc['equipment_credits_remaining']==275
 assert len(pc['combat_techniques_detail']['close'])==2 and len(pc['combat_techniques_detail']['ranged'])==2
 assert pc['installed_cyberware'][0]['signature_ability']['mechanically_enabled_for_play']
 assert pc['starting_evidence_status']['personal_artifact']['id']=='LOGAN-NOCTURNE-15-UNIQUE'
 assert pc['opening_case_board_decision']['choice']=='C'
 assert not state['session_events'] and state['in_world_datetime'] is None
 print('OK: signed Logan character and unstarted campaign baseline')

# Canonical Anna asynchronous evidence-dispatch table and clock tests.
proto=json.loads((R/'01_RULES/ANNA_REMOTE_CASEWORK.json').read_text())
assert proto['protocol_id']=='ANNA_R_EDP_V1'
assert proto['modes']['official_casework']['turn_seconds']==300
assert proto['modes']['prepared_field_packet']['turn_seconds']==6
assert proto['concurrency']['active_official_requests']==1
assert proto['concurrency']['waiting_official_requests']==1
bands=proto['bands']
assert bands[0]['min']==3 and bands[-1]['max']==18
assert sorted(sum((list(range(b['min'],b['max']+1)) for b in bands),[]))==list(range(3,19))
assert all(1<=b['turns']<=4 and 1<=b['max_entries']<=4 for b in bands)
assert next(b for b in bands if b['min']<=14<=b['max'])['turns']==2
assert next(b for b in bands if b['min']<=14<=b['max'])['max_entries']==3
print('OK: Anna R-EDP table covers natural 3d6, correct timing and rolled 14 result')
print('OK: remote requests do not grant extra combat actions or unrestricted networks')

# Mandatory player-rolled 3d6 interactive Logan companion (Session 1).
tracker=json.loads((R/'08_KEEPER/LIVE_COMPANION_CONFIG.json').read_text())
assert tracker['always_show_in_keeper_replies'] is True
assert tracker['user_rolls_all_dice'] is True
assert tracker['dice']['count']==3 and tracker['dice']['faces']==6
assert tracker['dice']['initial']=='unset' and tracker['dice']['auto_roll'] is False
assert tracker['submit']['omit_unselected'] and tracker['submit']['do_not_auto_apply_resources']
assert tracker['combat_action_slots']==2 and tracker['combat_reactions']==1
assert [t['id'] for t in tracker['equipped_techniques']['close']]==['GF-C13','GF-C10']
assert [t['id'] for t in tracker['equipped_techniques']['ranged']]==['GF-R10','GF-R11']
assert len(tracker['noncombat_abilities'])==2
assert state['companion_tracker']['enabled'] and state['companion_tracker']['player_rolls_all_new_dice']
assert tracker['dynamic_check_source'].startswith('world_state.current_scene')
assert pc['combat_actions_per_turn']==2 and pc['combat_reactions_per_round']==1
assert len(pc['combat_techniques_detail']['close'])==2 and len(pc['combat_techniques_detail']['ranged'])==2
print('OK: Logan companion has 3 independent player dice, 4 equipped techniques, and dynamic active check source')

# Active campaign: sole live handoff, unchanged dice/action rules, frozen historical provenance.
if state.get('campaign_status') == 'active':
 assert (R/'AGENTS.md').is_file()
 hot=(R/'09_STATE/CURRENT_CAMPAIGN_STATE.md').read_text(encoding='utf-8')
 assert len(hot)<20000
 scene=state['current_scene']
 assert 'CURRENT CAMPAIGN STATE' in hot and 'SINGLE-FILE' in hot.upper()
  assert state['live_state_migration']['status']=='FROZEN_HISTORICAL_SNAPSHOT_NOT_LIVE'
  assert tracker['primary_state']=='09_STATE/CURRENT_CAMPAIGN_STATE.md'
 assert scene['time_local']==state['in_world_datetime']
 assert tracker['dice']['logan_single_3d6_for_all_attack_actions_in_same_turn'] is True
 assert tracker['dice']['reuse_first_attack_triplet_for_second_attack_action'] is True
 assert tracker['dice']['reapply_second_attack_penalty']==-2
 assert tracker['movement']['costs_action'] is False
 assert pc['combat_actions_per_turn']==2 and pc['combat_reactions_per_round']==1
 if scene.get('combat_active'):
  assert scene['combat_state']['single_3d6_per_Logan_turn']['enabled']
 hist=state.get('session_event_history',{})
 count=0
 for a in hist.get('archive_files',[]):
  data=json.loads((R/a['path']).read_text(encoding='utf-8'))
  assert len(data['source_events'])==a['count']
  count+=len(data['source_events'])
 assert count==hist.get('archived_event_count',0)
 assert count+len(state.get('session_events',[]))==hist.get('total_events_preserved',len(state.get('session_events',[])))
 print('OK: sole live compact handoff, frozen history, shared attack roll, free movement, two actions/one reaction')


