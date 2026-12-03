import json,pprint
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/metrics.json')
d=json.loads(p.read_text())
for k,v in d.items():
 print('\n',k, type(v))
 if isinstance(v,dict): print(list(v.keys())[:30])
 elif isinstance(v,list): print('len',len(v), 'first',v[:1])
