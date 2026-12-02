import json, hashlib
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
ev={"artifacts":[
 {"path":R+"/inputs_external/chimera-bench-v1.0.zip","role":"zenodo_zip","sha256":sha(R+"/inputs_external/chimera-bench-v1.0.zip")},
 {"path":R+"/prep/p0_receipt.json","role":"receipt","sha256":sha(R+"/prep/p0_receipt.json")}],
 "checks":{"md5":"f9c8d890f1a219ac60dec7b2184ed799","bytes":878617649,
 "repo_commit":"c0ada2ff045e1622ef39e4a25db34724813f378a","features_count":2921,"structures_count":2721,
 "note":"zip central directory contains 2,921 feature .pt files; extraction verified complete"}}
json.dump(ev,open(R+"/prep/p0_evidence.json","w"),indent=2)
print('ok')
