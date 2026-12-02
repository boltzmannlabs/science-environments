from sci_tools import terminal
r = terminal("sed -n '/def schedule/,/return/p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/scheduler.py | head -80", timeout=30)
print(r["output"][:5000])
