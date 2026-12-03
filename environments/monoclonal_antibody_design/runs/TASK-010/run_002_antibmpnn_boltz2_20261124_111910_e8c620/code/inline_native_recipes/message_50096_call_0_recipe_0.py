import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# P1 outputs declared: prep/subset_tierA_frozen.json, prep/freeze_manifest.json — both files, good.
ev={"artifacts":[
 {"path":R+"/prep/subset_tierA_frozen.json","role":"frozen_subset","sha256":sha(R+"/prep/subset_tierA_frozen.json")},
 {"path":R+"/prep/freeze_manifest.json","role":"freeze_artifact","sha256":sha(R+"/prep/freeze_manifest.json")}],
 "checks":{"tierA_n":75,"all_in_test_split":True,"all_features_present":True,"all_under_300kB_cap":True,"k":1,"seed":42},
 "outcome":"success",
 "summary":"Tier A frozen: 75 epitope-group test complexes (protein antigen, X-ray, res<=2.5A, feature<=300kB); all 75 verified in test split with features present; K=1 and seed=42 frozen in freeze manifest (BM-007 rule) before any scoring"}
json.dump(ev,open(R+'/prep/p1_evidence.json','w'),indent=2); print('ok')
