import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns/evidence_review_task011.json'
d=json.load(open(p))
print(d['phase'], d['run_id'], d.get('native_run_id'))
