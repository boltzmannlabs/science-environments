from pathlib import Path
import json
p=Path('/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/AbFlow/all_data/RAbD/test.json')
items=[json.loads(x) for x in p.read_text().splitlines() if x.strip()]
print('rabd_test_items',len(items))
print('has_5bv7', [x for x in items if x.get('pdb','').lower()=='5bv7'])
