import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
old=json.load(open(R+'/execution/plan.json'))
p=json.load(open(R+'/execution/plan_final.json'))
os={s['id']:s.get('required_endpoints') for s in old['stages']}
os['r-s2-codesign']=json.load(open(R+'/execution/replacement_s2_codesign.json')).get('required_endpoints',[])
for s in p['stages']:
    s['required_endpoints']=os[s['id'].removesuffix('-v2')] or []
json.dump(p,open(R+'/execution/plan_final.json','w'),indent=1)
print('ok')
