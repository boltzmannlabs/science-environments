import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
plan=json.load(open(ROOT+'/research/plan.json'))
print('endpoints:',[e['id'] for e in plan['endpoints']])
covered=set()
for s in plan['stages']:
    print(s['id'],'eps=',s['required_endpoints'])
    covered.update(s['required_endpoints'])
print('uncovered:',{e['id'] for e in plan['endpoints'] if e.get('required',True)}-covered)
