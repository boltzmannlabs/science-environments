import csv
from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/candidates.csv')
for r in csv.DictReader(open(p)):
 if r['candidate_id'].startswith('agcdr') or r['candidate_id'].startswith('cdr_gen'):
  if r['selection_status'].startswith('shortlisted'): print(r['candidate_id'],r['structure_file'])
