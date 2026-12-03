from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
for f in ["antigen_researcher_leaf.json","tool_scout_leaf.json","workflow_scientist_leaf.json","benchmark_analyst_leaf.json","evidence_reviewer_leaf.json"]:
    r=terminal(f"python3 {LED} --root {RUN} import-return --file {RUN}/research/{f} 2>&1 | sed -n '1,5p'")
    print(f,r["output"].strip())
r=terminal(f"python3 {LED} --root {RUN} import-plan --file {RUN}/execution/rebuild_plan.json 2>&1 | sed -n '1,5p'")
print("plan import:",r["output"].strip())
