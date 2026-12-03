import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
rep=json.load(open(R+'/execution/replacement_s4.json'))
orig=json.load(open(R+'/execution/plan.json'))
s4=[s for s in orig['stages'] if s['id']=='s4-epitope-abgen'][0]
print('orig operation:',s4['operation'])
print('new operation :',rep['operation'])
# make operation identical
rep['operation']=s4['operation']
json.dump(rep,open(R+'/execution/replacement_s4.json','w'),indent=1)
print('operation aligned')
