import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/research/phase1_workflow_portfolio_v1.json'
d=json.load(open(p))
print(json.dumps(d['recovery_plan_summary'],indent=1)[:2500])
print('=== graphs')
for g in d['graphs']:
    print('---',g.get('workflow_id'),'|',str(g.get('objective',''))[:200])
    print(json.dumps({k:v for k,v in g.items() if k in ('status','feasibility','stages','dependencies','required_inputs')},indent=1)[:1800])
