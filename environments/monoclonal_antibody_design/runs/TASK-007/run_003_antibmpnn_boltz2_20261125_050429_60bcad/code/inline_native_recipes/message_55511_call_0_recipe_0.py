from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
for cmd in ["status", "check-complete", "inspect"]:
    r = terminal(f"python3 {LEDGER} --root {ROOT} {cmd} 2>&1")
    print(f"=== {cmd} ===")
    print(r["output"][:4000])
    print()
