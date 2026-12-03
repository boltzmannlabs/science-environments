import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
d=json.load(open(R+'/execution/plan.json'))
print('readback OK; stages:',len(d['stages']),'endpoints:',len(d['endpoints']))
print([s['id'] for s in d['stages']])
# validate JSON structure expectations
ids={s['id'] for s in d['stages']}
for s in d['stages']:
    for dep in s['depends_on']: assert dep in ids,(s['id'],dep)
    assert s['workflow']=='wf-a-run005'
print('deps + workflow refs OK')
print('endpoint ids:',[e['id'] for e in d['endpoints']])
