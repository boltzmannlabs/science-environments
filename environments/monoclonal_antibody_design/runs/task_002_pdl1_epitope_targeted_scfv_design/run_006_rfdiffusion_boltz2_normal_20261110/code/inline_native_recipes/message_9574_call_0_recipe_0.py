import json
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/task003_cdrh3_designed.json')
d=json.load(open(p)); print(d if isinstance(d,dict) else str(d)[:1000])