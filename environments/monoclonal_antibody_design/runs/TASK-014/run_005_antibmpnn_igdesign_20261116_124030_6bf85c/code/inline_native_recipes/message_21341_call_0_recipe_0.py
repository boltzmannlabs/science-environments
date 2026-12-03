import json, hashlib, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
fc={}
for ex in ("hcdr3_1shot","hcdr3_best100","hcdr123_1shot","hcdr123_best100"):
    fc[ex]=open(os.path.join(R,"inputs",f"{ex}.yaml")).read()
p=os.path.join(R,"inputs","execution_records","full_config.json")
json.dump(fc,open(p,"w"),indent=1)
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
runp=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/run.json")
d=json.load(open(runp)); d["evidence"]["original_config_sha256"]=h
json.dump(d,open(runp,"w"),indent=1)
rh=hashlib.sha256(open(runp,'rb').read()).hexdigest()
ch=hashlib.sha256(open(os.path.join(A,"configs/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction.json"),'rb').read()).hexdigest()
print("full_config sha256:",h); print("run.json sha256:",rh); print("agent config sha256:",ch)
# run.yaml
yaml=f"""task_id: task_014_fxi_igdesign_cdr_redesign
run_id: run_002_igdesign_native_reconstruction
config:
  path: ../../../results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/run.json
  sha256: {rh}
config_sha256_16: {rh[:16]}
status: completed
workflow_id: igdesign_masked_native_reconstruction
consolidated_utc: '2026-11-16T15:10:00+00:00'
config_json: ../../../configs/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction.json
config_sha256: {ch}
"""
open(os.path.join(R,"run.yaml"),"w").write(yaml)
print("run.yaml written")
