from sci_tools import terminal
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r = terminal(f"grep -n 'def output_path\\|def artifact\\|def check_inputs\\|def ready\\|def reconcile\\|def resolved_stage' {LEDGER}")
print(r["output"])
