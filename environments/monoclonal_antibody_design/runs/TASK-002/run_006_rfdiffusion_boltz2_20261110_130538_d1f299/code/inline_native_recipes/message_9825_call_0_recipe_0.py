from pathlib import Path
import json,hashlib
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
q=R/'task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'; d=json.load(open(q/'evidence/mappings/path_manifest.json'))
for e in d['artifacts'][:2]:
 p=R.parent.parent/e['canonical_path'] if False else Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')/e['canonical_path']
 print(e['canonical_path'],e['sha256'],hashlib.sha256(p.read_bytes()).hexdigest(),e['sha256']==hashlib.sha256(p.read_bytes()).hexdigest())
