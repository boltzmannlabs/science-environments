import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
old=json.load(open(R+'/execution/plan.json'))
print('top-level keys:',list(old.keys()))
p=json.load(open(R+'/execution/plan_final.json'))
p['workflows']=old.get('workflows')
p['endpoints']=old['endpoints']
json.dump(p,open(R+'/execution/plan_final.json','w'),indent=1)
print('workflows type:',type(p['workflows']).__name__)
