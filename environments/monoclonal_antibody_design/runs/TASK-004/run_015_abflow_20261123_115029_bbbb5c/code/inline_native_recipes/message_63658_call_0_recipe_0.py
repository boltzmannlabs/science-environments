import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
p=json.load(open(R+'/execution/plan_final.json'))
for s in p['stages']:
    for i in s['inputs']:
        if i.get('from_stage'):
            i['from_stage']=i['from_stage']+'-v2'
    s['depends_on']=[d+'-v2' if not d.endswith('-v2') else d for d in s['depends_on']]
# r-s3-identity must depend on codesign too, and r-s4 on identity (already). Add codesign as second parent for identity.
for s in p['stages']:
    if s['id']=='r-s3-identity-v2' and 'r-s2-codesign-v2' not in s['depends_on']:
        s['depends_on'].append('r-s2-codesign-v2')
json.dump(p,open(R+'/execution/plan_final.json','w'),indent=1)
print('fixed')
