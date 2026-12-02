from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r = terminal(f"python3 {LED} --help; echo '==== CHECK-COMPLETE HELP ===='; python3 {LED} check-complete --help; echo '==== RECORD-REVIEW HELP ===='; python3 {LED} record-review --help")
print(r["output"][:12000])
