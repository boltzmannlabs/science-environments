from sci_tools import terminal
import json
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/tool_health_repair_20261125T094950Z/task7-pending-marker-reconciliation.json"
r=terminal(f"cat {p}")
print(r["output"][:4000])
print("=== controller.before.json (task7 recovery) ===")
r2=terminal("cat /home/boltzmann10/MONOCLONAL_SUBAGENT/task7_hy4_recovery_20261125T072736Z/task7_subagent/controller.before.json")
print(r2["output"][:3000])
