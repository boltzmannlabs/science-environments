import csv,json
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
for task,rid in [('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2'),('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow')]:
 p=R/task/rid/'candidates.csv'; print('\n',task)
 with open(p) as f:
  rd=csv.DictReader(f); print(rd.fieldnames); rows=list(rd)
 print(rows[:3])
