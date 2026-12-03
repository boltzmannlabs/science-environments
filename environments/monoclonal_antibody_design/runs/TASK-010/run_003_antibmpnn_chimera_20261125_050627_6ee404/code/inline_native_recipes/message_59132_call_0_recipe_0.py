from sci_tools import terminal
r = terminal("sed -n '160,215p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py", timeout=30)
print(r["output"][:4000])
