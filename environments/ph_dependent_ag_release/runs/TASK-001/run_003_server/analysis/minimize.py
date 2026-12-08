
import os
import subprocess

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    # Run energy minimization with 1 MPI rank
    cmd = [GMX, "mdrun", "-s", "solvated.tpr", "-o", "minimize.trr", "-deffnm", "minimize", "-nb", "cpu", "-ntomp", "4", "-ntmpi", "1"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=3600)
    print(name + " minimize: " + ("OK" if result.returncode == 0 else "FAIL"))
    if result.returncode != 0:
        print("  error: " + result.stderr[-500:])

print("All minimizations complete")
