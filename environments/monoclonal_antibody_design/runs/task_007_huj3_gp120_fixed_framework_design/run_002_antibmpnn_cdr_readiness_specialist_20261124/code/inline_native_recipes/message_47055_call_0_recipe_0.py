import json, subprocess

# Check what the continuation controller does and whether a new session would be a sanctioned resume path
p = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/continuation-latest.json"
print(open(p).read()[:2000])
