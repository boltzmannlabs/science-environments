from sci_tools import terminal
NH="/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor/native_helpers.py"
r=terminal(f"grep -n 'def families\\|def native_db\\|DB\\|state.db\\|state_v2\\|def session_info' {NH} | head -20")
print(r["output"])
