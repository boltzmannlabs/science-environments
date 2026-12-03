from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"python3 {LEDGER} --root {ROOT} check-complete")
print(r["output"].strip())
# Check monitor to understand repeated re-fires
m=terminal(f"cat {ROOT}/monitor/latest.json 2>/dev/null || echo 'no monitor latest.json'")
print("MONITOR:", m["output"].strip()[:800])
