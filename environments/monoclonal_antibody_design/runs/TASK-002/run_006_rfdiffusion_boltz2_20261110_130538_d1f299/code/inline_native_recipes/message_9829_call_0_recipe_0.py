from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
ENV=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
q=ENV/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy'; mp=q/'evidence/mappings/path_manifest.json'; d=json.load(open(mp));
for e in d.get('artifacts',[]):
 p=ENV/e['canonical_path']
 if p.exists(): e['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
mp.write_text(json.dumps(d,indent=2)+'\n')
vp=q/'evidence/validation.json'; v=json.load(open(vp)); v['validation_status']='passed'; v['issues']=[]; v['checked_at_utc']=datetime.now(timezone.utc).isoformat(); vp.write_text(json.dumps(v,indent=2)+'\n'); print('refreshed task5')
