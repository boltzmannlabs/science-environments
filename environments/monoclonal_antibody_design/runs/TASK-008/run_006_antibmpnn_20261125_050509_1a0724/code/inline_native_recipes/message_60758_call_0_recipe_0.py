from pathlib import Path
import json, hashlib
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
p=TASK/'.execution/imports/antibody-tool-scout-v2.json'
j=json.loads(p.read_text())
def sh(x):
    h=hashlib.sha256()
    with open(x,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
j['artifacts']=[a for a in j['artifacts'] if '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/' in a['path']]
json.dump(j,open(p,'w'),indent=2)
print('kept artifacts:',[Path(a['path']).name for a in j['artifacts']])
