from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"grep -n 'unknown stage\\|def cmd_decide\\|stages' {LED} | head -50")
print(r["output"][:6000])
