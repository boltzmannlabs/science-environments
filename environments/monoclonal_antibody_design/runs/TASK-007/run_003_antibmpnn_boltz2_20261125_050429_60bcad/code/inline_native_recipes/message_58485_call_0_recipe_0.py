from sci_tools import terminal
cfg="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json"
r=terminal(f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py --config {cfg} --read-only 2>&1")
print(r["output"][:5000])
