#!/usr/bin/env python3
"""Fast local index. Keeper mode prints truth (spoilers); public mode prints hook only.
Examples:
 python 10_TOOLS/lookup.py case 01
 python 10_TOOLS/lookup.py location TI-01
 python 10_TOOLS/lookup.py mod M23
 python 10_TOOLS/lookup.py close C03
 python 10_TOOLS/lookup.py closemod CM13
 python 10_TOOLS/lookup.py case 14 --keeper
"""
import json,sys,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
DATA={
'case':'07_CASES/case_index.json','location':'02_WORLD/locations.json',
'weapon':'04_EQUIPMENT/weapons.json','mod':'04_EQUIPMENT/attachments.json',
'cyber':'04_EQUIPMENT/cyberware.json','gear':'04_EQUIPMENT/field_gear.json',
'close':'04_EQUIPMENT/melee_weapons.json','closemod':'04_EQUIPMENT/melee_attachments.json',
}
def main(argv):
 if len(argv)<3 or argv[1] not in DATA:
  print(__doc__);return 2
 typ,key=argv[1],argv[2].strip();keeper='--keeper' in argv
 data=json.loads((R/DATA[typ]).read_text())
 match=[x for x in data if str(x.get('id','')).lower()==key.lower() or str(x.get('name','')).lower()==key.lower() or str(x.get('title','')).lower()==key.lower()]
 if not match:
  print('Not found. Use a canonical ID or name.');return 1
 item=match[0]
 if typ=='case' and not keeper:
  print(json.dumps({k:item.get(k) for k in ('id','title','primary_district','hook')},indent=2,ensure_ascii=False));return 0
 print(json.dumps(item,indent=2,ensure_ascii=False))
 if typ=='case':
  dossiers=list((R/'07_CASES/keeper').glob(f'CASE_{item["id"]}_*.md'))
  print('\nKEEPER DOSSIER:',dossiers[0].relative_to(R) if len(dossiers)==1 else 'UNRESOLVED')
 return 0
if __name__=='__main__':sys.exit(main(sys.argv))
