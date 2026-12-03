from pathlib import Path
from collections import defaultdict
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow')
for f in [base/'structures/reference_5BV7.pdb',base/'structures/task004_sample1_complex.pdb']:
 residues=defaultdict(set)
 for line in f.read_text().splitlines():
  if line.startswith('ATOM  '): residues[line[21].strip()].add((line[22:26].strip(),line[26]))
 print(f.name,{k:len(v) for k,v in residues.items()})
PY