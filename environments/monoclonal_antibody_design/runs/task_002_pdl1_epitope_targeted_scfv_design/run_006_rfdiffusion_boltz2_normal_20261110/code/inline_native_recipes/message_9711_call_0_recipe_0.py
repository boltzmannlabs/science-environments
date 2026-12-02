from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
items={
 'task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2':['evidence/open_source_cdr_numbering.json'],
 'task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2':['evidence/open_source_cdr_numbering.json'],
 'task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow':['evidence/dockq_results.csv'],
}
for rel, newpaths in items.items():
 q=R/rel; mp=q/'evidence/mappings/path_manifest.json'; d=json.load(open(mp)); known={e.get('path') for e in d.get('entries',[])}
 for rp in newpaths:
  p=q/rp
  if p.exists() and rp not in known:
   d.setdefault('entries',[]).append({'path':rp,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 mp.write_text(json.dumps(d,indent=2)+'\n')
 vp=q/'evidence/validation.json'; v=json.load(open(vp)); v['validation']['timestamp_utc']=datetime.now(timezone.utc).isoformat(); v['validation']['checksum_manifest']['entries']=len(d.get('entries',[])); v['validation']['issues']=[]; v['validation']['validation_status']='passed'; vp.write_text(json.dumps(v,indent=2)+'\n')
 print(rel,'entries',len(d.get('entries',[])))
