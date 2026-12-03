from sci_tools import terminal
r = terminal("sed -n '1,140p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/runner.py", timeout=30)
print(r["output"][:6000])
