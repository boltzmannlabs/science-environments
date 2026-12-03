import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/research/records/monoclonal-evidence-reviewer-v2_record.json'
d=json.load(open(p))
for c in d.get('child_returns',[]): print(c.get('worker'),c.get('native_run_id'),c.get('record_path'))
