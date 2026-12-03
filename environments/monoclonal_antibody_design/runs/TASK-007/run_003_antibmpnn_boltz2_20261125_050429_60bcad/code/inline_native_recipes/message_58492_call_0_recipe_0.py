from sci_tools import terminal
# The controller had previously set enabled=false on verified_complete. Check current live config.
import json
cfg="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json"
d=json.load(open(cfg))
print("enabled:",d.get("enabled"))
print("repair note present:",bool(d.get("_repair")))
