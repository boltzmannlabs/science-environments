from sci_tools import terminal
r=terminal("grep -n 'def \\|families\\|routing\\|closure\\|known_session' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py | head -80")
print(r["output"][:6000])
