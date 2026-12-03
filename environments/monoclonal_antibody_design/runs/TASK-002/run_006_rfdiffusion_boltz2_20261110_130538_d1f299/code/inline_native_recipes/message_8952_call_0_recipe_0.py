import json
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/evidence')
for fn in ['antibmpnn_aar.json','cdr_generator_aar.json','agcdr_rmsd_correct.json']:
 d=json.load(open(R/fn)); print(fn)
 for x in d[:3]: print(x)
