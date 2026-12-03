import json
a = json.load(open('/tmp/w3_rerun/w3_collect.json'))
b = json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/W3/outputs/w3_collect.json'))
diffs = [k for k in set(a)|set(b) if a.get(k)!=b.get(k)]
print('json keys differing:', diffs)
for k in diffs[:3]: print(k, a.get(k), '||', b.get(k))
