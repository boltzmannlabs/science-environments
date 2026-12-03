import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(NEW+'/execution/plan.json'))
s2=[s for s in plan['stages'] if s['id']=='s2-agcdr-submit'][0]
rep=dict(s2)
rep['id']='s2-agcdr-submit-v2'
rep['outputs']=[{'path':'runs/s2_agcdr/out_manifest.json'}]  # file manifest replaces directory slot
json.dump(rep,open(NEW+'/execution/replacement_s2.json','w'),indent=1)
print('replacement written; outputs:',rep['outputs'])
