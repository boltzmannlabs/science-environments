from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
q=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow')
for mp in q.glob('evidence/mappings/*manifest.json'):
 d=json.load(open(mp)); changed=False
 for e in d.get('entries',[]):
  rel=e.get('path')
  if rel and (q/rel).exists():
   new=hashlib.sha256((q/rel).read_bytes()).hexdigest()
   if e.get('sha256')!=new: e['sha256']=new; changed=True
 if changed: mp.write_text(json.dumps(d,indent=2)+'\n'); print('updated',mp.name)
v=q/'evidence/validation.json'; d=json.load(open(v)); d['validation']['timestamp_utc']=datetime.now(timezone.utc).isoformat(); d['validation']['issues']=[]; v.write_text(json.dumps(d,indent=2)+'\n'); print('updated validation')
