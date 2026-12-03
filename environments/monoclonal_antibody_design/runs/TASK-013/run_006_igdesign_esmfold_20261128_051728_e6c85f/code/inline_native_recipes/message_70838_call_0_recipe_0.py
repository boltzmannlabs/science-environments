from sci_tools import terminal
import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
files=["execution/reaffirmation_return_payload.json","research/tool_scout_leaf.json","research/workflow_scientist_leaf.json","research/benchmark_analyst_leaf.json","research/evidence_reviewer_leaf.json"]
for f in files:
    r=terminal(f"python3 {LED} --root {RUN} import-return --file {RUN}/{f} 2>&1 | sed -n '1,6p'")
    print(f, "->", r["output"].strip()[:250])
r=terminal(f"python3 {LED} --root {RUN} import-plan --file {RUN}/execution/rebuild_plan.json 2>&1 | sed -n '1,6p'")
print("PLAN:",r["output"].strip())
print(terminal(f"python3 {LED} --root {RUN} status 2>&1 | python3 -c 'import sys,json; d=json.load(sys.stdin); print(\"findings\",len(d[\"findings\"]),\"returns\",len(d[\"returns\"]),\"coverage\",sorted(set(x[\"worker\"] for x in d[\"returns\"])))'")["output"])
