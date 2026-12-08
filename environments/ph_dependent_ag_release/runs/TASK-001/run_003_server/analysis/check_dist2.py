import os, subprocess

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"

def parse_gro(path):
    with open(path) as f:
        lines = f.readlines()
    n = int(lines[1].strip())
    atoms = []
    for i in range(n):
        s = lines[2+i]
        x, y, z = float(s[20:28]), float(s[28:36]), float(s[36:44])
        atoms.append((x, y, z))
    return atoms

# Just check one system
name = "parent_ph6"
d = os.path.join(RUN, "sim", name)
p_at = parse_gro(d + "/protein_c.gro")
w_at = parse_gro(d + "/water.gro")
# Check distance between closest protein and water atom (sample)
import random
min_dist = 999
for i in range(0, len(p_at), 10):
    px, py, pz = p_at[i]
    for j in range(0, len(w_at), 10):
        wx, wy, wz = w_at[j]
        dist = ((px-wx)**2 + (py-wy)**2 + (pz-wz)**2)**0.5
        if dist < min_dist:
            min_dist = dist
print(name, "min dist (sampled):", min_dist)
min_x = min(a[0] for a in p_at)
min_y = min(a[1] for a in p_at)
min_z = min(a[2] for a in p_at)
max_x = max(a[0] for a in p_at)
max_y = max(a[1] for a in p_at)
max_z = max(a[2] for a in p_at)
print(name, "protein bbox:", (min_x, min_y, min_z), (max_x, max_y, max_z))
print(name, "water atoms:", len(w_at), "protein atoms:", len(p_at))
