import json, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
os.makedirs(NEW+'/runs/s3_realize/out_v2',exist_ok=True)
rep=json.load(open(NEW+'/execution/replacement_s3v2.json'))
rep['outputs']=[{'path':'runs/s3_realize/out_v2/out_manifest.json'}]
json.dump(rep,open(NEW+'/execution/replacement_s3v2.json','w'),indent=1)
print('distinct output slot set')
