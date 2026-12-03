from pathlib import Path
import json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
for task,run in [('task_002_pdl1_epitope_targeted_scfv_design','20261110_rf_antibody_boltz2'),('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2'),('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow'),('task_005_gal3bp_glycan_aware_interface_refinement','20261110_cdrh3_boltz2_glycan_prodigy')]:
 root=base/task/run
 print('\n',task)
 for p in root.rglob('*.json'):
  try:d=json.loads(p.read_text())
  except:continue
  text=json.dumps(d).lower()
  keys=[k for k in ['pae','ipae','interface_pae','dockq','salt','rmsd','hbond','sasa','md','affinity','humanness','liability','interface_similarity'] if k in text]
  if keys: print(p.relative_to(root),keys)
