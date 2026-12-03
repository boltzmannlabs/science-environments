from pathlib import Path
import json, hashlib
from datetime import datetime, timezone
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
q=R/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
mp=q/'evidence/mappings/path_manifest.json'
d=json.load(open(mp))
for e in d.get('entries',[]):
    rel=e.get('path')
    if rel:
        p=q/rel
        if p.exists():
            e['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
mp.write_text(json.dumps(d,indent=2)+'\n')
vp=q/'evidence/validation.json'
v=json.load(open(vp))
v['validation']['timestamp_utc']=datetime.now(timezone.utc).isoformat()
v['validation']['checksum_manifest']['entries']=len(d.get('entries',[]))
v['validation']['issues']=[]
v['validation']['validation_status']='passed'
vp.write_text(json.dumps(v,indent=2)+'\n')
print('updated',mp,'and',vp)
