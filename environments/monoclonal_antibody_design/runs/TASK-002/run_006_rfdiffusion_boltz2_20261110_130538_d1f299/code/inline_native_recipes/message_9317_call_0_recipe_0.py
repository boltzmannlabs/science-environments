from pathlib import Path
import json,csv,hashlib
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
all_ok=True
for tid,rid in tasks.items():
 q=R/'results'/tid/rid
 issues=[]
 for mp in (q/'evidence/mappings').glob('*manifest.json'):
  d=json.load(open(mp))
  for e in d.get('entries',[]):
   rel=e.get('path'); exp=e.get('sha256')
   if rel and exp:
    p=q/rel
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=exp: issues.append('checksum:'+rel)
 with open(q/'candidates.csv',newline='') as f: c=list(csv.DictReader(f))
 with open(q/'shortlist.csv',newline='') as f: s=list(csv.DictReader(f))
 ids={r['candidate_id'] for r in c}; sids={r['candidate_id'] for r in s}
 if len(ids)!=len(c): issues.append('duplicate candidate ids')
 if not sids<=ids: issues.append('shortlist membership')
 for r in c:
  sp=r.get('structure_file','')
  if sp and not (q/sp).exists(): issues.append('missing:'+sp)
 status=json.load(open(q/'evidence/validation.json'))['validation']['validation_status']
 if status!='passed': issues.append('validation status '+str(status))
 print(tid, 'PASS' if not issues else 'ISSUES '+str(issues))
 all_ok &= not issues
print('ALL_OK',all_ok)
