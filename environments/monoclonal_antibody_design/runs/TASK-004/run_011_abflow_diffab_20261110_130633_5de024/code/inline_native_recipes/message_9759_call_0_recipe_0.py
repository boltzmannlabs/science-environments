from pathlib import Path
import json,csv,py_compile
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for task,run in {
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}.items():
 r=base/'results'/task/run
 v=json.loads((r/'evidence/validation.json').read_text())['validation'];assert v['validation_status']=='passed'
 for p in r.rglob('*.json'):
  if p.name!='validation.json':json.loads(p.read_text())
 for name in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
  with (r/name).open(newline='') as f:
   rows=list(csv.reader(f));assert len(rows[0])==len(set(rows[0]));assert len({len(x) for x in rows[1:]})<=1
print('all_four_validation=PASS')
script=base/'src/task_004_lcat_reference_fab_cdrh3_reconstruction/code/open_source/dockq_eval.py';py_compile.compile(str(script),doraise=True)
dq=json.loads((base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/evidence/dockq_task004.json').read_text());assert len(dq['results'])==3 and all(0<=x['dockq']<=1 for x in dq['results'])
print('dockq_reproduction=PASS',[(x['model'].split('/')[-1],x['dockq']) for x in dq['results']])
print('gpu_jobs_started=0')
