from pathlib import Path
import json,csv,hashlib
ENV=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
RES=ENV/'results'
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
all_ok=True
for tid,rid in tasks.items():
 q=RES/tid/rid; issues=[]
 for mp in (q/'evidence/mappings').glob('*manifest.json'):
  d=json.load(open(mp)); arr=d.get('artifacts',d.get('entries',[]))
  for e in arr:
   rel=e.get('canonical_path') or e.get('path'); exp=e.get('sha256')
   p=ENV/rel if e.get('canonical_path') else q/rel
   if rel and exp and (not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=exp): issues.append('checksum:'+rel)
 with open(q/'candidates.csv',newline='') as f: c=list(csv.DictReader(f))
 with open(q/'shortlist.csv',newline='') as f: s=list(csv.DictReader(f))
 ids={r['candidate_id'] for r in c}; sids={r['candidate_id'] for r in s}
 if len(ids)!=len(c): issues.append('duplicate IDs')
 if not sids<=ids: issues.append('shortlist not subset')
 v=json.load(open(q/'evidence/validation.json')); status=v.get('validation_status') or v.get('validation',{}).get('validation_status')
 print(tid, 'PASS' if not issues and status=='passed' else (issues,status))
 all_ok &= not issues and status=='passed'
print('ALL_OK',all_ok)
