from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s02_glycan_conformers.py")
t = p.read_text()
i = t.index("extra_atoms = [")
print(t[i:i+300])
