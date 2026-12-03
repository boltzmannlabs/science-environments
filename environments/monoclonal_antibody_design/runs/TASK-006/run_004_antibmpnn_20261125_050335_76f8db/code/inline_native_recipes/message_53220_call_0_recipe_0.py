from sci_tools import read_file, terminal
import json

# Latest monitor state + ledger inspection
d = read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/monitor/latest.json")
print(d["content"][:6000])
print()
out = terminal("""sqlite3 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/.execution/ledger.sqlite3 ".tables" && echo --- && sqlite3 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/.execution/ledger.sqlite3 "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;" """, timeout=60)
print(out["output"])
