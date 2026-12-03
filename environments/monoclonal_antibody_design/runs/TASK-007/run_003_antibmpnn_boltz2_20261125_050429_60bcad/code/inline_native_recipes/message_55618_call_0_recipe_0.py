from sci_tools import terminal
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# Check init implementation for idempotency/clobber behavior
r = terminal(f"grep -n 'def cmd_init\\|def init\\|already\\|exists\\|INSERT' {LEDGER} | head -30")
print(r["output"])
