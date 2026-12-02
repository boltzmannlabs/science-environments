from sci_tools import terminal
import json,hashlib
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
c=json.loads(terminal("python3 %s --root %s check-complete"%(L,R))["output"])
rec={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-02a7f2bc","native_run_id":"sa-0-02a7f2bc",
     "phase":"result_review","verdict":"accept_with_notes","plan_sha256":c["plan_sha256"],"results_sha256":c["results_sha256"],
     "unresolved_required":[],
     "artifacts":[{"path":"review/final_result_review.json","sha256":hashlib.sha256(open(R+"/review/final_result_review.json",'rb').read()).hexdigest()}]}
p=R+"/review/final_review_receipt.json";json.dump(rec,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s record-review --file %s"%(L,R,p))
print("record-review",o["exit_code"],o["output"][:600],o.get("stderr","")[:300])
print("check-complete",terminal("python3 %s --root %s check-complete"%(L,R))["output"][:600])