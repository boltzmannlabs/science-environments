from sci_tools import terminal
# Find config for task7 campaign controller
r=terminal("grep -rln 'task_007_huj3\\|20261125_050429_60bcad' /home/boltzmann10/MONOCLONAL_SUBAGENT --include='*.json' --include='*.yaml' 2>/dev/null | head -20")
print(r["output"])
