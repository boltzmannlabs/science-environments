import os, subprocess, math

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"

def parse_gro(path):
    with open(path) as f:
        lines = f.readlines()
    n = int(lines[1].strip())
    atoms = []
    for i in range(n):
        parts = lines[2+i].split()
        atoms.append((float(parts[1]), float(parts[2]), float(parts[3])))
    return atoms, lines[-1]

for name in ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]:
    d = os.path.join(RUN, "sim", name)
    # Reset topology
    subprocess.run(["cp", os.path.join(RUN, "prepared", name + "_topol.top"), d + "/protein_orig.top"], timeout=30)
    # Center in 4.0 nm box
    subprocess.run([GMX, "editconf", "-f", "protein.gro", "-o", "centered.gro", "-c", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    # Solvate (water around origin)
    subprocess.run([GMX, "solvate", "-p", "protein_orig.top", "-o", "solvated.gro", "-cs", "spc216.gro", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    # Parse both files
    p_at, p_box = parse_gro(d + "/centered.gro")
    w_at, w_box = parse_gro(d + "/solvated.gro")
    # Find protein bounding box
    min_x = min(a[0] for a in p_at)
    min_y = min(a[1] for a in p_at)
    min_z = min(a[2] for a in p_at)
    max_x = max(a[0] for a in p_at)
    max_y = max(a[1] for a in p_at)
    max_z = max(a[2] for a in p_at)
    # Shift water so protein is at center of box
    cx = (max_x + min_x) / 2
    cy = (max_y + min_y) / 2
    cz = (max_z + min_z) / 2
    # Water is centered at (2.0, 2.0, 2.0)
    shift_x = 2.0 - cx
    shift_y = 2.0 - cy
    shift_z = 2.0 - cz
    # Shift water by (shift_x, shift_y, shift_z)
    shifted_w = []
    for x, y, z in w_at:
        nx = x + shift_x
        ny = y + shift_y
        nz = z + shift_z
        # Apply periodic boundary conditions
        nx = nx % 4.0
        ny = ny % 4.0
        nz = nz % 4.0
        shifted_w.append((nx, ny, nz))
    # Write combined gro
    with open(d + "/combined.gro", "w") as f:
        f.write("protein+water\n")
        f.write(" " + str(len(p_at) + len(shifted_w)) + "\n")
        for i, (x, y, z) in enumerate(p_at):
            f.write("%5d%-5s%8.3f%8.3f%8.3f%2d%2d\n" % (i+1, "PRO", x, y, z, 1, 1))
        for i, (x, y, z) in enumerate(shifted_w):
            f.write("%5d%-5s%8.3f%8.3f%8.3f%2d%2d\n" % (len(p_at)+i+1, "SOL", x, y, z, 1, 1))
        f.write(p_box)
    # grompp
    r = subprocess.run([GMX, "grompp", "-f", RUN+"/mdp/minimization.mdp", "-c", "combined.gro", "-p", "protein_orig.top", "-o", "solvated.tpr", "-maxwarn", "5"],
                       cwd=d, capture_output=True, text=True, timeout=300)
    # minimize
    r = subprocess.run([GMX, "mdrun", "-s", "solvated.tpr", "-deffnm", "minimize", "-ntomp", "4", "-ntmpi", "1"],
                       cwd=d, capture_output=True, text=True, timeout=3600)
    print(name, "minimize:", "OK" if r.returncode == 0 else "FAIL " + r.stderr[-200:])
print("done")
