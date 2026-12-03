from sci_tools import terminal
import json, hashlib, os
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md"
TASKSHA="77d187e06045af6c24f840f35f541fc6d8bb5e9ae81bc055660cc70e6dd58420"

def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# In-root artifacts: the leaf record itself + criteria freeze + task file (task file is outside root -> exclude; use in-root only)
inroot = {
 "self": lambda p: {"path": p, "sha256": sha(p), "role": "leaf_research_record"}
}
files=["antigen_researcher_v2_task10.json","tool_scout_v2_task10.json","benchmark_analyst_task10.json","workflow_scientist_task10_corrected.json","evidence_reviewer_task10.json"]
for f in files:
    src=f"{RR}/research_records/{f}"
    d=json.load(open(src))
    # Scope artifacts to only in-root files that exist; keep full original artifact list in a separate field
    orig=d.get("artifacts",[])
    d["original_artifact_references"]=orig
    keep=[]
    for a in orig:
        p=a.get("path","")
        if p.startswith(RR+"/") and os.path.isfile(p):
            keep.append({"path":p,"sha256":a.get("sha256") or sha(p),"role":a.get("role","source")})
    # Always include the record itself and criteria freeze
    keep.append({"path":src,"sha256":sha(src),"role":"leaf_research_record"})
    cf=f"{RR}/criteria_freeze.json"
    keep.append({"path":cf,"sha256":sha(cf),"role":"criteria_freeze"})
    # dedupe by path
    seen=set(); kk=[]
    for a in keep:
        if a["path"] not in seen: seen.add(a["path"]); kk.append(a)
    d["artifacts"]=kk
    dst=f"{RR}/research_records/{f.replace('.json','_import.json')}"
    json.dump(d,open(dst,'w'),indent=2)
    r=terminal(f"{LED} import-return --file {dst} 2>&1",timeout=30)
    print(f,"->",r["output"][:300])
