import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
p4=[s for s in plan['stages'] if s['id']=='P4_converter_build'][0]
print(p4['command'])
