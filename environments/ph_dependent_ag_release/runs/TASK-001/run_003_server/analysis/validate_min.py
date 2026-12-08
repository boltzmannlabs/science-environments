import os, subprocess

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
name = "parent_ph6"
d = os.path.join(RUN, "sim", name)

def run(cmd, cwd, timeout=600):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)

# Fix mdp: use rlist instead of obsolete cutoffs-pme, verlet-buffer-tolerance
mdp = os.path.join(RUN, "mdp", "minimization.mdp")
# grompp with solv.gro + topol.top
r = run([GMX, "grompp", "-f", mdp, "-c", "solv.gro", "-p", "topol.top", "-o", "em.tpr", "-maxwarn", "5"], d)
print("grompp:", r.returncode)
if r.returncode != 0:
    print(r.stderr[-500:])
    raise SystemExit
# minimize
r = run([GMX, "mdrun", "-s", "em.tpr", "-deffnm", "em", "-ntomp", "4", "-ntmpi", "1"], d, timeout=1800)
print("mdrun:", r.returncode)
# check energy
for line in open(d+"/em.log"):
    if "Potential Energy" in line or "Maximum force" in line or "not finite" in line.lower() or "converged" in line.lower():
        print(line.strip())
