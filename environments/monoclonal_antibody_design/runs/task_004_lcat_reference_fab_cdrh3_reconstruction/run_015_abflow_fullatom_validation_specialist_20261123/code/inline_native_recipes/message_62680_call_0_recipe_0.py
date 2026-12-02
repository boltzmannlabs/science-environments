import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
w=json.load(open(R+'/research/workflow_tr4.json'))
print('=== preconditions ===')
for x in w['cross_cutting_preconditions_main']:
    print('-',str(x)[:300])
print()
print('=== workflow graphs ===')
g=w['workflow_graphs']
print(type(g))
if isinstance(g,dict):
    for k,v in g.items():
        print('##',k)
        print(str(v)[:2500])
        print()
elif isinstance(g,list):
    for x in g:
        print('##',x.get('id') or x.get('name'))
        print(str(x)[:2500])
        print()
