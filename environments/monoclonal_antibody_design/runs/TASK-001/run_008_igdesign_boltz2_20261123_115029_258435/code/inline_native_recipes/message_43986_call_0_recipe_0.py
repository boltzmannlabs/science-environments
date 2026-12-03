from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s9_publish.py")
t = p.read_text()
t = t.replace('(E / f"src/{TID}/{RID}/inputs/saved_artifacts.csv").parent.mkdir(parents=True, exist_ok=True)\n', '')
p.write_text(t)
print("removed stray line")
