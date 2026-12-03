import json
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/task003_candidate_aar.json')
d=json.loads(p.read_text());print(d['results'][:3]);print({x['selection_status'] for x in d['results']})