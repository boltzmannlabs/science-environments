from sci_tools import read_file
import json
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/actual-abb2-addendum-freeze-events.json"
print(read_file(p)["content"][:4000])