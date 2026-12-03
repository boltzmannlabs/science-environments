from sci_tools import terminal
r=terminal("ls -la /home/boltzmann10/.sci/subagent-runs/ 2>/dev/null | head -30; echo '=== controller tick CLI? ==='; sed -n '260,330p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py")
print(r["output"][:8000])
