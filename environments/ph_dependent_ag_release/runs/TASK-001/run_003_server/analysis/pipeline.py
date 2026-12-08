import os, subprocess
RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
for name in ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]:
    d = os.path.join(RUN, "sim", name)
    # Reset top, editconf, solvate, combine, grompp, mdrun
    subprocess.run(["cp", os.path.join(RUN, "prepared", name + "_topol.top"), d + "/protein_orig.top"], timeout=30)
    subprocess.run([GMX, "editconf", "-f", "protein.gro", "-o", "centered.gro", "-c", "-box", "4.0", "4.0", "4.0"], cwd=d, capture_output=True, timeout=300)
    subprocess.run([GMX, "solvate", "-p", "protein_orig.top", "-o", "solvated.gro", "-cs", "spc216.gro", "-box", "4.0", "4.0", "4.0"], cwd=d, capture_output=True, timeout=300)
    p = open(d + "/centered.gro").readlines()
    w = open(d + "/solvated.gro").readlines()
    pa, wa = int(p[1].strip()), int(w[1].strip())
    open(d + "/combined.gro", "w").writelines(["p+w\n " + str(pa+wa) + "\n"] + p[2:-1] + w[2:-1] + [p[-1]])
    r = subprocess.run([GMX, "grompp", "-f", RUN+"/mdp/minimization.mdp", "-c", "combined.gro", "-p", "protein_orig.top", "-o", "solvated.tpr", "-maxwarn", "5"], cwd=d, capture_output=True, text=True, timeout=300)
    r = subprocess.run([GMX, "mdrun", "-s", "solvated.tpr", "-deffnm", "minimize", "-ntomp", "4", "-ntmpi", "1"], cwd=d, capture_output=True, text=True, timeout=3600)
    print(name, "minimize:", "OK" if r.returncode == 0 else "FAIL " + r.stderr[-200:])
print("done")
