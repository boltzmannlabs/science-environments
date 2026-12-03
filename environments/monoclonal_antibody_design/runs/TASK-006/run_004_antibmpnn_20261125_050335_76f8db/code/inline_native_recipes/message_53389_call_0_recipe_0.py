from sci_tools import terminal
out = terminal(f"/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py import-plan --help && echo ===== && /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py import-return --help", timeout=60)
print(out["output"][:5000])
