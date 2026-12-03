import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=root+'/research/replacement_EVAL_AAR.json'; d=json.load(open(p))
for a in d['inputs']:
    a.pop('from_stage',None); a['sha256']=sha(root+'/'+a['path'])
write_file(p,json.dumps(d,indent=2)+'\n'); print('inputs now plain verified')
