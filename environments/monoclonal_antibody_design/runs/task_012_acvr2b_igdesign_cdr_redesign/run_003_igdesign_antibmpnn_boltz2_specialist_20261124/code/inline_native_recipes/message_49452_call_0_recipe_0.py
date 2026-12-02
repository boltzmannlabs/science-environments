import json,glob,os
# any verified assembled handoffs anywhere in campaign task roots
for root in glob.glob('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_0*'):
    for p in glob.glob(root+'/**/handoff_assembled.json',recursive=True)+glob.glob(root+'/**/handoff_receipt*.json',recursive=True):
        d=json.load(open(p)); print(p.replace('/home/boltzmann10/new_agent_scienece_env/antibody_design/',''), '-> run_id=',d.get('run_id'))
