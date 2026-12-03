import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
plan=json.load(open(R+'/.execution/plan.json'))
for e in plan.get('endpoints',[]):
    print(e['id'],'|',e.get('control_id'),'|',e['definition'][:90])
print('=== stage endpoints')
for s in plan.get('stages',[]):
    print(s['id'], s.get('required_endpoints'))
