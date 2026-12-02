# Re-run the repository-local validation script logic from its retained output by checking final JSON and core package invariants.
import csv, json
from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
for task,run in tasks.items():
 res=base/'results'/task/run; src=base/'src'/task/'runs'/run
 v=json.loads((res/'evidence/validation.json').read_text())
 p=json.loads((src/'provenance.json').read_text())
 with (res/'candidates.csv').open(newline='') as f: c=list(csv.DictReader(f))
 with (res/'shortlist.csv').open(newline='') as f: s=list(csv.DictReader(f))
 assert v['validation']['validation_status']=='passed', (task,v)
 assert v['validation']['candidate_counts']['shortlist_membership_valid']
 assert p['task_id']==task and p['run_id']==run
 assert p['canonical_result_root']==f'results/{task}/{run}'
 assert len(c)>=len(s)
 print(task, 'PASS', 'inventory',len(c),'shortlist',len(s),'structures',v['validation']['structures']['structure_model_count'])
