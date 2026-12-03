import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/'
ws=json.load(open(R+'antibody_workflow_scientist_v2.research.json'))
for f in ws['findings']:
    print('---', f.get('finding_id'))
    for k in ('title','summary','recommendation'):
        v=f.get(k)
        if isinstance(v,str) and len(v)>300: v=v[:300]+'...'
        print(f'  {k}: {v}')
print()
print('=== WS artifacts ===')
for a in ws['artifacts']:
    print('-', a.get('path',a))
