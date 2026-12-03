from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# find WORKERS definition and record_review body + check_complete
r=terminal(f"grep -n 'WORKERS' {LED} | head; echo ====; sed -n '545,575p' {LED}; echo ==== CHECKCOMPLETE; grep -n 'def check_complete' {LED}; sed -n '580,625p' {LED}")
print(r["output"][:9000])
