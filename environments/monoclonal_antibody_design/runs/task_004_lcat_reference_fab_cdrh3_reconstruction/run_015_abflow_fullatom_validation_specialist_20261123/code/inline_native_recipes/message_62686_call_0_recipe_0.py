import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
w=json.load(open(R+'/research/workflow_tr4.json'))
a=[g for g in w['workflow_graphs'] if g['graph_id']=='WF4-A'][0]
for s in a['stages']:
    print('====',s['stage_id'],s['name'])
    print(' depends:',s.get('depends_on'),'| resource:',s.get('resource_class'))
    for c in s.get('commands',[]): print('  CMD:',str(c)[:500])
    print('  gate:',str(s.get('gate'))[:300])
    print('  outputs:',str(s.get('outputs'))[:250])
    print()
