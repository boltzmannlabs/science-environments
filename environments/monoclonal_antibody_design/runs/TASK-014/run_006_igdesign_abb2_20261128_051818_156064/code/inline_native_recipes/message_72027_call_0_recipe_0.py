from sci_tools import terminal
import json,hashlib,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
p=R+"/review/final_result_review.json"
print("exists",os.path.exists(p))
d=json.load(open(p))
print("sha256",hashlib.sha256(open(p,'rb').read()).hexdigest())
print("keys",list(d.keys()))
for k in ["phase","verdict","unresolved_required","native_run_id","run_id","worker","plan_sha256","results_sha256","scientific_execution_performed"]:
    print(k,d.get(k))
print("findings",[f.get("finding_id") if isinstance(f,dict) else f for f in d.get("findings",[])])
# native receipt
rid="sa-0-02a7f2bc"
np="/home/boltzmann10/.sci/subagent-runs/%s.json"%rid
print("native",os.path.exists(np))
if os.path.exists(np):
    x=json.load(open(np)); print(x.get("specialist"),x.get("status"),x.get("finished_at"))