import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/'
ba=json.load(open(R+'monoclonal_benchmark_analyst.research.json'))
print('BLOCKERS:', ba.get('blockers'))
for f in ba['findings']:
    print('####', f['finding_id'])
    print((f.get('claim') or '')[:1600]); print()
