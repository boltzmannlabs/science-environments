from sci_tools import terminal
out=terminal("sed -n 220,380p /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py",timeout=60)
print(out["output"][:16000])
