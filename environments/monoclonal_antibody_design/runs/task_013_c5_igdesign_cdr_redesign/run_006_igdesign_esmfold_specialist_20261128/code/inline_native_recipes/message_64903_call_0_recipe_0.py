from sci_tools import terminal
import json, hashlib
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign.md"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# add manifest hash to manifest itself via separate sidecar
m=json.load(open(RUN+"/configs/stage_manifest.json"))
h=hashlib.sha256(open(RUN+"/configs/stage_manifest.json",'rb').read()).hexdigest()
json.dump({"stage_manifest_sha256":h,"frozen_before_generation":True}, open(RUN+"/configs/manifest_hash.json","w"), indent=2)
print("manifest sha256:",h)
# init ledger
r=terminal(f"python3 {LED} --root {RUN} init --task-id task_013_c5_igdesign_cdr_redesign --task-file {TASK} 2>&1 | sed -n '1,40p'")
print("INIT:", r["output"])
print(terminal(f"python3 {LED} --root {RUN} status 2>&1 | sed -n '1,60p'")["output"])
