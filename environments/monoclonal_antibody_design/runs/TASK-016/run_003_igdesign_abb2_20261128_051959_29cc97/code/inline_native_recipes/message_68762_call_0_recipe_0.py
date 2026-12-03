import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=R+'/inputs/execution_records/evidence_S3_r3.json'
ev=json.load(open(p))
scr=f'{R}/raw/scrmsd_all_r1.json'
if not any(a['path']==scr for a in ev['artifacts']):
    ev['artifacts'].append({'path':scr,'sha256':hashlib.sha256(open(scr,'rb').read()).hexdigest()})
ev['endpoints'][0]['evidence_path']='raw/scrmsd_all_r1.json'
open(p,'w').write(json.dumps(ev,indent=2))
print('artifacts now',len(ev['artifacts']))
