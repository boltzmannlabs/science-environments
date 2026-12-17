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
    # Create water in 4.0 nm box
    subprocess.run([GMX, "solvate", "-o", "water.gro", "-cs", "spc216.gro", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    # Center protein in 4.0 nm box
    subprocess.run([GMX, "editconf", "-f", "protein.gro", "-o", "protein_c.gro", "-c", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    p_at = parse_gro(d + "/protein_c.gro")
    w_at = parse_gro(d + "/water.gro")
    # Protein center
    cx = sum(a[0] for a in p_at) / len(p_at)
    cy = sum(a[1] for a in p_at) / len(p_at)
    cz = sum(a[2] for a in p_at) / len(p_at)
    # Shift water so protein center is at (2,2,2)
    sx, sy, sz = 2.0 - cx, 2.0 - cy, 2.0 - cz
    sw = [((x+sx)%4.0, (y+sy)%4.0, (z+sz)%4.0) for x, y, z in w_at]
    # Write combined gro
    with open(d + "/combined.gro", "w") as f:
        f.write("p+w\n " + str(len(p_at)+len(sw)) + "\n")
        for i, (x, y, z) in enumerate(p_at):
            f.write("%5d%-5s%8.3f%8.3f%8.3f%2d%2d\n" % (i+1, "PRO", x, y, z, 1, 1))
        for i, (x, y, z) in enumerate(sw):
            f.write("%5d%-5s%8.3f%8.3f%8.3f%2d%2d\n" % (len(p_at)+i+1, "SOL", x, y, z, 1, 1))
        f.write("    4.000000    4.000000    4.000000\n")
    # grompp
    r = subprocess.run([GMX, "grompp", "-f", RUN+"/mdp/minimization.mdp", "-c", "combined.gro", "-p", "protein_orig.top", "-o", "solvated.tpr", "-maxwarn", "5"],
                       cwd=d, capture_output=True, text=True, timeout=300)
    # minimize
    r = subprocess.run([GMX, "mdrun", "-s", "solvated.tpr", "-deffnm", "minimize", "-ntomp", "4", "-ntmpi", "1"],
                       cwd=d, capture_output=True, text=True, timeout=3600)
    print(name, "minimize:", "OK" if r.returncode == 0 else "FAIL " + r.stderr[-200:])
print("done")
