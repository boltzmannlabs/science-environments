import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
plan=json.load(open(R+'/.execution/plan.json'))
for s in plan['stages']:
    if s['id']=='S_boltz2_metrics': print(json.dumps(s['inputs'],indent=1))
