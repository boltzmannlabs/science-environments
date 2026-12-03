import json, hashlib, shutil, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for src,dst in [('results/raw/boltz2_structures_manifest_v2.json','results/raw/boltz2_structures_manifest_v3.json'),('results/raw/boltz2_jobs_v2.json','results/raw/boltz2_jobs_v3.json')]:
    shutil.copyfile(R+'/'+src, R+'/'+dst); print(dst, sha(R+'/'+dst))
p=R+'/.execution/replacement_boltz2_predict_v3.json'
d=json.load(open(p)); d['id']='S_boltz2_predict_v3'
d['outputs']=[{"path":"results/raw/boltz2_structures_manifest_v3.json"},{"path":"results/raw/boltz2_jobs_v3.json"}]
json.dump(d,open(p,'w'),indent=2)
