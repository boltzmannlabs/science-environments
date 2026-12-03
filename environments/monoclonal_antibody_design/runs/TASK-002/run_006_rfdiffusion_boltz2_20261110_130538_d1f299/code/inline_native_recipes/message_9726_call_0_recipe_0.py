import json
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/open_source_cdr_numbering.json')
d=json.load(open(p))['results']; vals=[v['mean_cdr_identity'] for k,v in d.items() if k!='_reference_h5']; print(min(vals),max(vals));
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/open_source_cdr_numbering.json')
d=json.load(open(p))['results']; print([v['position_identity'] for v in d.values()])
