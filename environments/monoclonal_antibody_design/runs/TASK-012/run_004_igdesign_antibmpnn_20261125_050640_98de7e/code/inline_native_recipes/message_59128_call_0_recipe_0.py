from sci_tools import terminal, search_files
r=terminal("echo '=== controller files ==='; find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 3 -name '*.py' | sort | head -60; echo '=== task12 dir ==='; find /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task12_subagent -maxdepth 2 | sort")
print(r["output"][:8000])
