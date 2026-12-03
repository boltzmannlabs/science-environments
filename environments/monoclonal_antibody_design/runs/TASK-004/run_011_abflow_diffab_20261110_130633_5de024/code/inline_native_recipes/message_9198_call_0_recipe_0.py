from pathlib import Path
import csv,json,hashlib,py_compile
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
for task,run in tasks.items():
 src=base/'src'/task/'runs'/run;res=base/'results'/task/run
 v=json.loads((res/'evidence/validation.json').read_text())['validation'];assert v['validation_status']=='passed';assert v['candidate_counts']['shortlist_membership_valid'];assert v['candidate_counts']['inventory']==v['candidate_counts']['unique_inventory']
 for x in ['evidence/raw','evidence/reference','evidence/mappings']:assert (res/x).exists()
 p=json.loads((src/'provenance.json').read_text());assert p.get('task_id',p.get('task'))==task and p.get('run_id')==run
 for f in res.rglob('*.json'):
  if f.name!='validation.json':json.loads(f.read_text())
 for f in (src.parent.parent/'code').rglob('*.py'):py_compile.compile(str(f),doraise=True)
 for n in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
  with (res/n).open(newline='') as fh:
   rows=list(csv.reader(fh));assert len(rows[0])==len(set(rows[0]));assert len({len(r) for r in rows[1:]})<=1
 print(task,'PASS inventory='+str(v['candidate_counts']['inventory']),'shortlist='+str(v['candidate_counts']['shortlist']))
print('all_four_tasks_pass')
