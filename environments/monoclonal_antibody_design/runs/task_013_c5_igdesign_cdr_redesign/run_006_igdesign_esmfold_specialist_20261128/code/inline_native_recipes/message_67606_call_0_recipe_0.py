from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"python3 {LED} --root {RUN} import-return --file {RUN}/research/antigen_researcher_leaf.json 2>&1 | sed -n '1,15p'")
print("RAW antigen leaf import:",r["output"])
