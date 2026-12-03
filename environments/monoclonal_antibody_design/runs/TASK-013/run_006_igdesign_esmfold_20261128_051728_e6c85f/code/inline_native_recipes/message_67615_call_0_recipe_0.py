from sci_tools import terminal
import os
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
os.remove(RUN+"/research/antigen_researcher_leaf.import.json")
for f in ["tool_scout_leaf.json","workflow_scientist_leaf.json","benchmark_analyst_leaf.json","evidence_reviewer_leaf.json"]:
    r=terminal(f"python3 {LED} --root {RUN} import-return --file {RUN}/research/{f} 2>&1 | sed -n '1,10p'")
    print(f, r["output"].strip()[:300])
print(terminal(f"python3 {LED} --root {RUN} status 2>&1 | python3 -c 'import sys,json; d=json.load(sys.stdin); print(\"findings\",len(d[\"findings\"]),\"returns\",len(d[\"returns\"]),\"worker_coverage\",d.get(\"worker_coverage\"))'")["output"])
