from sci_tools import terminal
r = terminal("sed -n '120,163p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py; echo '=== main/cli ==='; sed -n '215,320p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py", timeout=30)
print(r["output"][:6000])
