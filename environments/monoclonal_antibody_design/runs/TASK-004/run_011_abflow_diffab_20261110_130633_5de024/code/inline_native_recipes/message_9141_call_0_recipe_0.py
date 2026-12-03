import json,pprint
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/metrics.json')
d=json.loads(p.read_text())
for k,v in d.items():
 print('\n',k, type(v))
 if isinstance(v,dict): print('keys',list(v.keys())[:20])
 elif isinstance(v,list): print('len',len(v), 'first',v[:2])
