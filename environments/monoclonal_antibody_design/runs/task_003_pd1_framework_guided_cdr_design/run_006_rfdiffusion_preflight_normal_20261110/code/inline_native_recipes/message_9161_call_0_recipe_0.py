from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
runs={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
for t,r in runs.items():
 d=base/'results'/t/r
 v=json.load((d/'evidence/validation.json').open())
 print(t, v['validation_status'], v.get('issues',[]))
# verify source required files
for t in runs:
 d=base/'src'/t
 missing=[x for x in ['approaches.md','workflow.md','code','runs'] if not (d/x).exists()]
 print('SRC',t,'missing',missing)
# verify task1 no working tree changes in its paths
import subprocess
out=subprocess.check_output(['git','-C',str(base.parent.parent),'diff','--name-only','--','environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization','environments/antibody_design/results/task_001_her2_trastuzumab_interaction_optimization'],text=True)
print('TASK1_CHANGED',out.strip() or 'none')