from sci_tools import terminal
r = terminal("sed -n '370,410p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py; echo ===; sed -n '640,675p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", timeout=30)
print(r["output"][:4000])
