from sci_tools import terminal
import json,hashlib,subprocess
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=N+"/execution/evidence_C_BUNDLE_V2.json";ev=json.load(open(p))
ev["artifacts"]=[{"path":x["path"],"sha256":sha(N+"/"+x["path"])} for x in ev["artifacts"]]
for e in ev.get("endpoints",[]):
    if e["evidence_path"] not in [x["path"] for x in ev["artifacts"]]:
        ev["artifacts"].append({"path":e["evidence_path"],"sha256":sha(N+"/"+e["evidence_path"])})
json.dump(ev,open(p,"w"),indent=1)
r=subprocess.run(["python3",L,"--root",N,"validate","--stage","C_BUNDLE_V2","--evidence",p],capture_output=True,text=True)
print("C_BUNDLE_V2",r.returncode,r.stdout[:300],r.stderr[:150])
print(terminal("python3 %s --root %s check-complete"%(L,N))["output"][:450])