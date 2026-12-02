from sci_tools import terminal
import json,hashlib,os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
p=N+"/review/final_independent_result_review_v2.json"
sha=hashlib.sha256(open(p,'rb').read()).hexdigest()
print("review sha",sha,"matches leaf",sha=="f266b54b792bf8b6a3c77a34c93193d81bbbc16cc1f4d0a2d114390e97d77c70")
d=json.load(open(p));print("verdict",d.get("verdict"),"unresolved",d.get("unresolved_required"),"phase",d.get("phase"),"native",d.get("native_run_id"))
c=json.loads(terminal("python3 %s --root %s check-complete"%(L,N))["output"])
rec={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-de9c1805","native_run_id":"sa-0-de9c1805",
 "phase":"result_review","verdict":"accept_with_notes","plan_sha256":c["plan_sha256"],"results_sha256":c["results_sha256"],
 "unresolved_required":[],"artifacts":[{"path":"review/final_independent_result_review_v2.json","sha256":sha}]}
q=N+"/review/final_review_receipt_v2.json";json.dump(rec,open(q,"w"),indent=1)
o=terminal("python3 %s --root %s record-review --file %s"%(L,N,q))
print("record-review",o["exit_code"],o["output"][:300])
print("check-complete",terminal("python3 %s --root %s check-complete"%(L,N))["output"][:400])