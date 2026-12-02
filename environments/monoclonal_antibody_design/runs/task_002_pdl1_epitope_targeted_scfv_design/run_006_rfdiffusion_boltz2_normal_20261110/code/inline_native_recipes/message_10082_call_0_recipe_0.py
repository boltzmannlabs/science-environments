from pathlib import Path
import json
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
for rel in ['task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow']:
 q=R/rel; d=json.load(open(q/'evidence/mappings/path_manifest.json')); print(rel, [e.get('canonical_path') for e in d.get('artifacts',[])])
