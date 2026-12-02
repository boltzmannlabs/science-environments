from sci_tools import terminal
import json, hashlib
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
leaves=[("antigen-researcher-v2","antigen_researcher_leaf.json","sa-0-047f085e"),
        ("antibody-tool-scout-v2","tool_scout_leaf.json","sa-1-6961323c"),
        ("antibody-workflow-scientist-v2","workflow_scientist_leaf.json","sa-0-5c5c8f68"),
        ("monoclonal-benchmark-analyst","benchmark_analyst_leaf.json","sa-2-65b97dd7"),
        ("monoclonal-evidence-reviewer-v2","evidence_reviewer_leaf.json","sa-0-86dd4812")]
for worker,f,nid in leaves:
    d=json.load(open(RUN+"/research/"+f))
    # verify native_run_id matches and findings have required fields
    assert d["native_run_id"]==nid, (worker,d.get("native_run_id"),nid)
    for x in d["findings"]:
        for k in ["finding_id","claim","basis","sources","uncertainty","affected_stages","owner"]:
            assert k in x, (worker,x.get("finding_id"),k)
    r=terminal(f"python3 {LED} --root {RUN} import-return --file {RUN}/research/{f} 2>&1 | sed -n '1,10p'")
    print(worker, nid, r["output"].strip()[:250])
