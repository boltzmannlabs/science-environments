from sci_tools import terminal
import json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
d=json.load(open(R+"/execution/CTRL_AUDIT_stage.json"))
orig=json.load(open(R+"/execution/frozen_plan.json"))
s=next(x for x in orig["stages"] if x["id"]=="CTRL")
for k in ("workflow","operation","required_endpoints"): d[k]=s[k]
p=R+"/execution/CTRL_AUDIT_stage.json"; json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage CTRL_LOCAL_REPLAY --file %s --reason 'Truthful reconciliation: manual artifact audit of already-executed native-reconstruction pools; preserves original workflow/operation/required endpoints; no generation re-run.'"%(L,R,p))
print("rc",o["exit_code"],o["output"][:900],o.get("stderr","")[:400])