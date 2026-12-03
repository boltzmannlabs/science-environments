import json
from sci_tools import write_file
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/plan.json'
d=json.load(open(p))
for s in d['stages']:
    for a in s['inputs']:
        if a.get('from_stage'):
            a.pop('sha256',None)
write_file(p,json.dumps(d,indent=2)+'\n')
print('fixed', sum(1 for s in d['stages'] for a in s['inputs'] if a.get('from_stage')))
