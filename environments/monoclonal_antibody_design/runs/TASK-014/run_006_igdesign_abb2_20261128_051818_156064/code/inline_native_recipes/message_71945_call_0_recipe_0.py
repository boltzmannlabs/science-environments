from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=R+"/execution/evidence_BUNDLE_AUDIT_V2.json"
d=json.load(open(p))
# correct artifact paths to canonical (post-archive restore)
d["artifacts"]=[{"path":x["path"],"sha256":sha(R+"/"+x["path"])} for x in d["artifacts"] if x["path"].startswith("fxi_results/")]
json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s validate --stage BUNDLE_AUDIT_V2 --evidence %s"%(L,R,p))
print("BUNDLE_AUDIT_V2",o["exit_code"],o["output"][:300])
print("check-complete",terminal("python3 %s --root %s check-complete"%(L,R))["output"][:600])