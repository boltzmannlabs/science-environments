import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
p=json.load(open(R+'/execution/plan_final.json'))
for s in p['stages']: print(s['id'],'deps=',s['depends_on'],'inputs=',[i.get('from_stage') for i in s['inputs']])
