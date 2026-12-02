from sci_tools import terminal
r=terminal("grep -n 'state.db\\|sqlite3.connect\\|def db' /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor/native_helpers.py | head -20 && echo '=== controller db setup ===' && grep -n 'sqlite3.connect\\|state.db\\|closing' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py | head -20")
print(r["output"])
