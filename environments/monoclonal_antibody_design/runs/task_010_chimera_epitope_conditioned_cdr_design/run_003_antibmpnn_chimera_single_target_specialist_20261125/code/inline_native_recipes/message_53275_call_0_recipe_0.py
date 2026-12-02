import json
plan = json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/.execution/plan_v1.json'))
print("PLAN KEYS:", list(plan.keys()))
for s in plan.get('stages', []):
    print(s.get('id'), '|', s.get('workflow'), '|', s.get('depends_on'), '|', s.get('hypothesis','')[:80])
