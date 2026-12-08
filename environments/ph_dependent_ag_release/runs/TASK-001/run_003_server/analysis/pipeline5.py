import os, subprocess

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"

for name in ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]:
    d = os.path.join(RUN, "sim", name)
    subprocess.run([GMX, "solvate", "-o", "water.gro", "-cs", "spc216.gro", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    subprocess.run([GMX, "editconf", "-f", "protein.gro", "-o", "protein_c.gro", "-c", "-box", "4.0", "4.0", "4.0"],
                   cwd=d, capture_output=True, timeout=300)
    with open(d + "/protein_c.gro") as f:
        pl = f.readlines()
    with open(d + "/water.gro") as f:
        wl = f.readlines()
    # pl[2:] includes the box vector line at the end
    # wl[2:-1] is the water atoms, wl[-1] is the box vector
    with open(d + "/combined.gro", "w") as f:
        f.write("protein+water\n")
        f.write(" " + str(int(pl[1].strip()) + int(wl[1].strip())) + "\n")
        f.writelines(pl[2:-1] + wl[2:-1])
        f.write(pl[-1])
    r = subprocess.run([GMX, "grompp", "-f", RUN+"/mdp/minimization.mdp", "-c", "combined.gro", "-p", "protein_orig.top", "-o", "solvated.tpr", "-maxwarn", "5"],
                       cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        print(name, "grompp FAIL:", r.stderr[-300:])
        continue
    r = subprocess.run([GMX, "mdrun", "-s", "solvated.tpr", "-deffnm", "minimize", "-ntomp", "4", "-ntmpi", "1"],
                       cwd=d, capture_output=True, text=True, timeout=3600)
    print(name, "minimize:", "OK" if r.returncode == 0 else "FAIL " + r.stderr[-200:])
print("done")
