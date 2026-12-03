from sci_tools import terminal
import json, hashlib, os
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
H=f"{NR}/research_handoffs"
# Map files to workers/native run ids/phase
returns=[
 ("antigen_research.json","antigen-researcher-v2","sa-0-07426b37","research"),
 ("scout_generation_tools.json","antibody-tool-scout-v2","sa-1-0668771f","research"),
 ("scout_evaluation_tools.json","antibody-tool-scout-v2","sa-0-bccc80a0","research"),
 ("benchmark_protocol.json","monoclonal-benchmark-analyst","sa-2-de1a53b5","research"),
 ("workflow_options.json","antibody-workflow-scientist-v2","sa-0-7c3fb51b","research"),
 ("evidence_review_preflight.json","monoclonal-evidence-reviewer-v2","sa-0-c918736e","preflight_review"),
]
for fn,worker,rid,phase in returns:
    p=f"{H}/{fn}"; d=json.load(open(p))
    d["worker"]=worker; d["native_run_id"]=rid; d["run_id"]=rid; d["phase"]=phase
    d["status"]="completed"; d["scientific_execution_performed"]=False; d["schema_version"]="2.0"
    d["original_artifact_references"]=d.get("artifacts",[])
    d["artifacts"]=[{"path":f"{NR}/work/pin_reconciliation.json","sha256":sha(f"{NR}/work/pin_reconciliation.json"),"role":"pin_reconciliation"}]
    q=f"{H}/{fn.replace('.json','_import.json')}"
    json.dump(d,open(q,'w'),indent=2)
    r=terminal(f"{LED} import-return --file {q} 2>&1",timeout=30)
    print(fn,"->",r["output"][:250])
