import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns/evidence_review_task011.json'
d=json.load(open(p))
print('keys:',list(d))
print(json.dumps(d,indent=1)[:2500])
