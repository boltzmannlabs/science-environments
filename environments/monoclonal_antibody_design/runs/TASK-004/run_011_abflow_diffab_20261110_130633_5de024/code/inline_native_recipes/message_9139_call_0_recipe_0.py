import json
from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
for t,r in [('task_005_gal3bp_glycan_aware_interface_refinement','20261110_cdrh3_boltz2_glycan_prodigy'),('task_002_pdl1_epitope_targeted_scfv_design','20261110_rf_antibody_boltz2'),('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2'),('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow')]:
 d=json.loads((base/t/r/'metrics.json').read_text())
 def walk(x):
  if isinstance(x,dict):
   for k,v in x.items():
    if k in ('candidate_id','id') or 'cand' in str(k): yield (k,v)
    yield from walk(v)
  elif isinstance(x,list):
   for v in x: yield from walk(v)
 print(t, list(walk(d))[:20])
