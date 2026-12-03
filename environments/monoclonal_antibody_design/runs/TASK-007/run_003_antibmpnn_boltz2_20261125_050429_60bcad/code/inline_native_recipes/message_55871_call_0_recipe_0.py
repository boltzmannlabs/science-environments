from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"python3 {LEDGER} --root {ROOT} ready && echo '---STATUS---' && python3 {LEDGER} --root {ROOT} status")
print(r["output"][:4000])
