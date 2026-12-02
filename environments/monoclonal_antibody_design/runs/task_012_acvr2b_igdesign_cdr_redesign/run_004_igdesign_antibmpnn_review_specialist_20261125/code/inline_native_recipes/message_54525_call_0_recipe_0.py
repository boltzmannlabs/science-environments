from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"grep -n 'def record_review\\|def _review\\|record-review\\|result_review\\|consequential\\|def check_complete' {LED} | head -40; echo ====; sed -n '270,330p' {LED}")
print(r["output"][:9000])
