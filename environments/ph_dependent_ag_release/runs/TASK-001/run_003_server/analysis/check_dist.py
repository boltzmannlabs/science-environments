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

for name in ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]:
    d = os.path.join(RUN, "sim", name)
    # Create water in 4.0 nm box (origin-centered)
    subprocess.run([GMX, "solvate", "-o", "water.gro", "-cs", "spc216.gro", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    # Center protein in 4.0 nm box
    subprocess.run([GMX, "editconf", "-f", "protein.gro", "-o", "protein_c.gro", "-c", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    # Parse both
    p_at = parse_gro(d + "/protein_c.gro")
    w_at = parse_gro(d + "/water.gro")
    # Check distance between closest protein and water atom
    min_dist = 999
    for px, py, pz in p_at:
        for wx, wy, wz in w_at:
            dist = ((px-wx)**2 + (py-wy)**2 + (pz-wz)**2)**0.5
            if dist < min_dist:
                min_dist = dist
    print(name, "min dist:", min_dist)
    # If min_dist < 0.2, there's overlap
    # The protein is centered at (2,2,2), water is also centered at (2,2,2)
    # So they overlap!
    # The solution: shift the water to be away from the protein
    # The protein bounding box:
    min_x = min(a[0] for a in p_at)
    min_y = min(a[1] for a in p_at)
    min_z = min(a[2] for a in p_at)
    max_x = max(a[0] for a in p_at)
    max_y = max(a[1] for a in p_at)
    max_z = max(a[2] for a in p_at)
    print(name, "protein bbox:", (min_x, min_y, min_z), (max_x, max_y, max_z))
    # The water is in a 4.0 nm box, centered at (2,2,2)
    # The protein is also centered at (2,2,2)
    # So they overlap!
    # The solution: use a different approach
    # Use gmx solvate with the protein structure
    # But gmx solvate doesn't have a -f flag
    # The solution: use a different force field or approach
    print(name, "water atoms:", len(w_at), "protein atoms:", len(p_at))
print("done")
