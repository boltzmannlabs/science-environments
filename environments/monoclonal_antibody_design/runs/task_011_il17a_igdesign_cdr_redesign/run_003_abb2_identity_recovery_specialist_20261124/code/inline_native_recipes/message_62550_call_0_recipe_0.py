import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research/phase1_workflow_portfolio_v1.json'
d=json.load(open(p))
for g in d['graphs']:
    print('===',g.get('workflow_id'))
    print(json.dumps(g,indent=1)[:3000])
