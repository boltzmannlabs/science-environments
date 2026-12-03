from sci_tools import terminal
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r = terminal(f"grep -n 'def check_complete\\|def completion\\|def validate\\|required_outputs\\|deliverable' {LEDGER}")
print(r["output"])
