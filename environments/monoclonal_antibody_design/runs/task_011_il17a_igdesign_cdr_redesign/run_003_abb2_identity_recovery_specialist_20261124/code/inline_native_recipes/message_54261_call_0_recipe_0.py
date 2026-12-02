import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
plan=json.load(open(R+'/.execution/plan.json'))
for s in plan['stages']:
    if s['id'] in ('S_boltz2_panel','S_boltz2_predict','S_boltz2_metrics'):
        print(s['id'], 'kind=',s.get('kind'), 'outputs=', s.get('outputs'))
        print('  endpoints=',[(e['id'], e['definition'][:100], e.get('control_id')) for e in plan['endpoints'] if e['id'] in s['required_endpoints']])
