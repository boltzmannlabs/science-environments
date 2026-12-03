import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=R+'/.execution/evidence_predict_v2.json'
d=json.load(open(p))
d['artifacts']=[
 {"path":"results/raw/boltz2_structures_manifest_v3.json","sha256":hashlib.sha256(open(R+'/results/raw/boltz2_structures_manifest_v3.json','rb').read()).hexdigest()},
 {"path":"results/raw/boltz2_jobs_v3.json","sha256":hashlib.sha256(open(R+'/results/raw/boltz2_jobs_v3.json','rb').read()).hexdigest()},
]
d['endpoints'][0]['evidence_path']='results/raw/boltz2_structures_manifest_v3.json'
json.dump(d,open(R+'/.execution/evidence_predict_v3.json','w'),indent=2)
