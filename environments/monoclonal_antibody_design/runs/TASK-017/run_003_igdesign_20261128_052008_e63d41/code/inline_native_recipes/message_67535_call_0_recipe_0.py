import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/research/replacement_BUNDLE.json'; d=json.load(open(p))
d['depends_on']=['EVAL_AAR','GEN_HCDR3','GEN_HCDR123']
for a in d['inputs']:
    a.pop('from_stage',None)
    a['sha256']=hashlib.sha256(open(root+'/'+a['path'],'rb').read()).hexdigest()
write_file(p,json.dumps(d,indent=2)+'\n'); print('fixed')
