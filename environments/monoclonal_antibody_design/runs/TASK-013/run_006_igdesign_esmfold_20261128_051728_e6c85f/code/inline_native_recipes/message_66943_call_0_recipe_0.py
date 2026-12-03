RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
CFG=RUN+"/configs/sampling_configs"
import os
for name in ["hcdr3_1shot","hcdr123_1shot","pilot_hcdr3"]:
    p=f"{CFG}/{name}.yaml"
    s=open(p).read().replace("lmdesign_num_pmpnn_seqs: 10","lmdesign_num_pmpnn_seqs: 1")
    open(p,"w").write(s)
    print(name, [l for l in s.splitlines() if "num_" in l])
# patch manifest sampling settings record of pmpnn seqs (freeze exact counts)
import json
m=json.load(open(RUN+"/configs/stage_manifest.json"))
m["sampling"]["budgets"]={"one_shot":1,"pool":100}
m["sampling"]["exact_counts"]={"one_shot":"1x1x1=1","pool":"10x10x1=100"}
json.dump(m,open(RUN+"/configs/stage_manifest.json","w"),indent=2)
import hashlib
h=hashlib.sha256(open(RUN+"/configs/stage_manifest.json",'rb').read()).hexdigest()
json.dump({"stage_manifest_sha256":h,"frozen_before_generation":True,"note":"amended before any generation to record exact 1-shot/pool counts"},open(RUN+"/configs/manifest_hash.json","w"),indent=2)
print("manifest sha256:",h)
