import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
sc=json.load(open(NEW+'/research/antibody_tool_scout_v2.research_update_20261124.json'))
for f in sc['findings']:
    print('####',f['finding_id'])
    print((f.get('claim') or '')[:700]); print()
ba=json.load(open(NEW+'/research/monoclonal_benchmark_analyst.research_update_20261124.json'))
print('====== ANALYST ======')
for f in ba['findings']:
    print('####',f['finding_id'])
    print((f.get('claim') or '')[:600]); print()
