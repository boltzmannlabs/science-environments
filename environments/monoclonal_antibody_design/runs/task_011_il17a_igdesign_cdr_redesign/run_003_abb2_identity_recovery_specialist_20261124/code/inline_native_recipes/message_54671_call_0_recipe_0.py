import json, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
arts=[{"path":f'results/structures_v2/{f}',"sha256":sha(R+'/results/structures_v2/'+f)} for f in sorted(os.listdir(R+'/results/structures_v2'))]
arts.append({"path":"results/raw/boltz2_jobs_v2.json","sha256":sha(R+'/results/raw/boltz2_jobs_v2.json')})
arts.append({"path":"results/raw/boltz2_structures_manifest_v2.json","sha256":sha(R+'/results/raw/boltz2_structures_manifest_v2.json')})
print(len(arts))
open(R+'/.execution/arts_predict.json','w').write(json.dumps(arts))
