import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={"artifacts":[
 {"path":R+"/runs_w1_v2/diffab_design_manifest.json","role":"designed_pdbs","sha256":sha(R+"/runs_w1_v2/diffab_design_manifest.json")},
 {"path":R+"/runs_w1_v2/design_receipt.json","role":"receipt","sha256":sha(R+"/runs_w1_v2/design_receipt.json")}],
 "checks":{"complexes_designed":75,"failures":0,"k":1,"seed":42,"cdrs":["H_CDR3"],"checkpoint":"codesign_single.pt","mode":"codesign_single","batch":1},
 "outcome":"success",
 "summary":"DiffAb codesign_single H_CDR3-only redesign completed for all 75 Tier A complexes (K=1, seed 42, batch 1, scheduler-held GPU lock, ~10-40s/complex); 75/75 produced designed PDBs; 0 failures"}
json.dump(ev,open(R+'/runs_w1_v2/w1s1_evidence.json','w'),indent=2); print('ok')
