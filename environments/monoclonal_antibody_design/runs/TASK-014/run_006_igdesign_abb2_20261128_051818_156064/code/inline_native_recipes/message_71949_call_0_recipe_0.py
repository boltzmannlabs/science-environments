from sci_tools import terminal
import json,hashlib,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=R+"/execution/evidence_BUNDLE_AUDIT_V2.json"; d=json.load(open(p))
d["artifacts"]=[{"path":f"fxi_results/{f}","sha256":sha(R+"/results/fxi_results/"+f)} for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]]
# endpoint evidence must be in artifacts too
for e in d["endpoints"]:
    ep=e["evidence_path"]
    if ep not in [a["path"] for a in d["artifacts"]]:
        d["artifacts"].append({"path":ep,"sha256":sha(R+"/"+ep)})
json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s validate --stage BUNDLE_AUDIT_V2 --evidence %s"%(L,R,p))
print(o["exit_code"],o["output"][:400],o.get("stderr","")[:150])
print(terminal("python3 %s --root %s check-complete"%(L,R))["output"][:500])