from pathlib import Path
inp = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/raw/tc01/ctrl_s1_input.txt").read_text().strip()
print(len(inp), inp.count(":"))