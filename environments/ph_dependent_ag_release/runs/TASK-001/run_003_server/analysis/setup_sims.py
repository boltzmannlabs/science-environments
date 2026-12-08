
import os
import shutil

RUN_DIR = os.getcwd()
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"

# Simulation conditions
SIMS = [
    ("parent_ph6", "prepared/parent_ph6_processed.gro", "prepared/parent_ph6_topol.top", 6.0),
    ("parent_ph8", "prepared/parent_ph8_processed.gro", "prepared/parent_ph8_topol.top", 8.0),
    ("fixed_ph6", "prepared/fixed_ph6_processed.gro", "prepared/fixed_ph6_topol.top", 6.0),
    ("fixed_ph8", "prepared/fixed_ph8_processed.gro", "prepared/fixed_ph8_topol.top", 8.0),
]

for name, gro, top, ph in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    os.makedirs(sim_dir, exist_ok=True)
    shutil.copy(gro, os.path.join(sim_dir, "protein.gro"))
    shutil.copy(top, os.path.join(sim_dir, "protein.top"))
    print(f"Set up {name}: {gro} -> {sim_dir}")

print("All simulation directories created")
