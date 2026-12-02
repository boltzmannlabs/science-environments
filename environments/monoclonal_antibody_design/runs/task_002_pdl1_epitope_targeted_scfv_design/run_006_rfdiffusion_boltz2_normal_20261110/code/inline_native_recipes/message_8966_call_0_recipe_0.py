import csv
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow')
with open(R/'candidates.csv') as f:
 for row in csv.DictReader(f): print(row['candidate_id'],row['workflow'],row['selection_status'])
