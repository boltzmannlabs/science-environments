import json,hashlib,os
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/execution/frozen_plan.json"
d=json.load(open(p))
R=os.path.dirname(os.path.dirname(p))
SRC="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/"
def inp(rel,sha):
    return [{"path":rel,"sha256":sha}]
EVAL={"path":os.path.join(R,"research/benchmark_protocol.md"),"sha256":hashlib.sha256(open(os.path.join(R,"research/benchmark_protocol.md"),"rb").read()).hexdigest()}
PLAN={"path":os.path.join(R,"execution/frozen_plan.json"),"sha256":None}
def planhash(): return hashlib.sha256(open(p,"rb").read()).hexdigest()
for s in d["stages"]:
    if not s["inputs"]:
        s["inputs"]=[dict(EVAL)]
print(json.dumps([s["id"] for s in d["stages"]]))
json.dump(d,open(p,"w"),indent=1)
from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("python3 %s --root %s import-plan --file %s"%(L,R,p))
print("rc",o["exit_code"],o["output"][:4000],o.get("stderr","")[:1500])