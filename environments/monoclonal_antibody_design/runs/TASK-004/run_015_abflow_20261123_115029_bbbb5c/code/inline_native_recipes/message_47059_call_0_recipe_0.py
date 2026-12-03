import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
plan=json.load(open(NEW+'/execution/plan.json'))
s3=[s for s in plan['stages'] if s['id']=='s3-realize'][0]
print('original depends_on:',s3['depends_on'])
rep=json.load(open(NEW+'/execution/replacement_s3.json'))
rep['depends_on']=list(s3['depends_on'])  # preserve dependency list
json.dump(rep,open(NEW+'/execution/replacement_s3.json','w'),indent=1)
print('depends_on restored to',rep['depends_on'])
