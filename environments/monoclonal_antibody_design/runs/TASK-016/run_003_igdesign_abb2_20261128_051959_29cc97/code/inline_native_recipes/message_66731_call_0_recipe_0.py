import json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
d=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
print('type',type(d), 'keys',list(d.keys()) if isinstance(d,dict) else None)
print('workflows type',type(d.get('workflows')), 'endpoints type', type(d.get('endpoints')))
print(json.dumps(d)[:400])
