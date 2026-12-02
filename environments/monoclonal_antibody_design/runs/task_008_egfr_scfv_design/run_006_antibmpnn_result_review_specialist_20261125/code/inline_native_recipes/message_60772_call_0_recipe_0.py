from pathlib import Path
import json
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
p=ROOT/'.execution/plan.json'
plan=json.loads(p.read_text())
full=[e['id'] for e in plan['endpoints']]
print('endpoint ids:',full)
plan['stages'][0]['required_endpoints']=full
json.dump(plan,open(p,'w'),indent=2)
print('fixed required_endpoints')
