import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
m=json.load(open(R+'/results/raw/boltz2_metrics.json'))
print(type(m), list(m)[:10] if isinstance(m,dict) else len(m))
print(json.dumps(m, indent=1)[:1500])
