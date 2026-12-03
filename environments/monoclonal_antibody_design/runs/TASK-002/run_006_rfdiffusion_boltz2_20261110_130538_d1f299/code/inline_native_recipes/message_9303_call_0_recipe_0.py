from pathlib import Path
import json, hashlib, csv, re
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
def sha(p):
 h=hashlib.sha256(); h.update(p.read_bytes()); return h.hexdigest()
def check_manifest(q):
 manifests=list((q/'evidence/mappings').glob('*manifest.json'))
 out=[]
 for m in manifests:
  try: d=json.load(open(m))
  except: continue
  entries=d.get('entries',[]) if isinstance(d,dict) else []
  # only path_manifest with hashes
  for e in entries:
   rel=e.get('path') or e.get('new_path') or e.get('packaged_path')
   expected=e.get('sha256')
   if not rel or not expected: continue
   p=q/rel
   out.append((str(m.relative_to(q)),rel,p.exists(),sha(p) if p.exists() else None,expected))
 return out
for tid,rid in tasks.items():
 q=R/'results'/tid/rid
 print('\n',tid)
 mm=check_manifest(q); bad=[x for x in mm if not x[2] or x[3]!=x[4]]
 print('manifest entries',len(mm),'bad',len(bad))
 for b in bad[:10]: print(' BAD',b)
 # candidate structure links
 with open(q/'candidates.csv',newline='') as f: rows=list(csv.DictReader(f))
 missing=[]
 for row in rows:
  p=row.get('structure_file','')
  if p and not (q/p).exists() and not p.startswith('evidence/'):
   missing.append((row.get('candidate_id'),p))
 with open(q/'shortlist.csv',newline='') as f: srows=list(csv.DictReader(f))
 print('candidate structure links missing',len(missing),missing[:3])
 # report/source links existence heuristics
 txt=(q/'report.md').read_text()
 print('report bytes',len(txt),'validation',json.load(open(q/'evidence/validation.json'))['validation'].get('issues'))
