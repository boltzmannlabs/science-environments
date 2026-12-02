from sci_tools import terminal
r=terminal("ps -eo pid,cmd | grep -i 'controller.py' | grep -v grep || echo 'no controller process'; echo '=== live config candidates ==='; grep -rln '\"alias\": \"task7_subagent\"\\|task7_subagent' /home/boltzmann10/MONOCLONAL_SUBAGENT --include='*.json' 2>/dev/null | head -30")
print(r["output"])
