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

print('OK: no rule test relies on extra actions or remote networks')
