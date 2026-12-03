from pathlib import Path
import json,csv,hashlib,re
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
for tid,rid in tasks.items():
 q=R/'results'/tid/rid
 bad=[]
 for m in (q/'evidence/mappings').glob('*manifest.json'):
  try:d=json.load(open(m))
  except:continue
  for e in d.get('entries',[]):
   rel=e.get('path'); exp=e.get('sha256')
   if rel and exp:
    p=q/rel
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=exp: bad.append(rel)
 # link checks
 with open(q/'candidates.csv',newline='') as f: cr=list(csv.DictReader(f))
 with open(q/'shortlist.csv',newline='') as f: sr=list(csv.DictReader(f))
 ids={r.get('candidate_id') for r in cr}; sids={r.get('candidate_id') for r in sr}
 missing_struct=[]
 for r in cr:
  p=r.get('structure_file','')
  if p and not (q/p).exists(): missing_struct.append((r.get('candidate_id'),p))
 print(tid, {'manifest_bad':bad,'candidate_count':len(cr),'shortlist_count':len(sr),'membership':sids<=ids,'missing_struct':missing_struct,'validation':json.load(open(q/'evidence/validation.json'))['validation']['validation_status']})
# scan canonical packages for obvious old flat result paths
for tid,rid in tasks.items():
 q=R/'results'/tid/rid
 old=[]
 for p in q.rglob('*'):
  if p.is_file() and p.suffix in {'.md','.json','.csv'}:
   txt=p.read_text(errors='ignore')
   if f'results/{tid}/' in txt and f'results/{tid}/{rid}' not in txt:
    old.append(str(p.relative_to(q)))
 print('old-path-scan',tid,old[:10], 'count',len(old))
