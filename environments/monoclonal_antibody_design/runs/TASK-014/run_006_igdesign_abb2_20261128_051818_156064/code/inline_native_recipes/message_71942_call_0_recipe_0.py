from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=R+"/execution/BUNDLE_audit_v2.json"; d=json.load(open(p))
# restore canonical output paths (the alias targets required deliverables)
plan=json.load(open(R+"/execution/frozen_plan.json"))
orig=next(x for x in plan["stages"] if x["id"]=="BUNDLE")
d["outputs"]=orig["outputs"]
json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage BUNDLE --file %s --reason 'Canonical deliverables must remain at required paths. Archive prior validated bytes, then revalidate identical unchanged bundle after AAR scope correction. No scientific content change.' --archive-overwritten-output"%(L,R,p))
print("replace",o["exit_code"],o["output"][:900],o.get("stderr","")[:300])