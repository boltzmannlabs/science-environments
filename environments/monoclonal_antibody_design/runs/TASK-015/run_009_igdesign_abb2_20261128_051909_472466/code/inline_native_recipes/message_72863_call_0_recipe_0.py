import json, datetime, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
p=PHASE+'/configs/frozen_settings.json'; d=json.load(open(p))
d['frozen_at']=now; d['frozen_at_note']='real UTC from datetime.now(timezone.utc); prior placeholder removed'
open(p,'w').write(json.dumps(d,indent=2)+'\n')
print('corrected frozen_at',now)
