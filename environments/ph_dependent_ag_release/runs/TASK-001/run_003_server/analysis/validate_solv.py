import os, subprocess

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
name = "parent_ph6"
d = os.path.join(RUN, "sim", name)

def run(cmd, cwd, timeout=300):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return r

# Fresh clean topology with no SOL
run(["cp", os.path.join(RUN, "prepared", name+"_topol.top"), d+"/topol.top"], d)
# editconf with 1.2 nm margin around protein (protein is ~7 nm across!)
r = run([GMX, "editconf", "-f", "protein.gro", "-o", "centered.gro", "-c", "-d", "1.2"], d)
print("editconf:", r.returncode)
# show box
r = run([GMX, "editconf", "-f", "centered.gro", "-o", "centered.gro", "-c"], d)
print("box:", open(d+"/centered.gro").readlines()[-1].strip())
# solvate solute mode: removes overlapping water, updates topology
r = run([GMX, "solvate", "-cp", "centered.gro", "-cs", "spc216.gro", "-p", "topol.top", "-o", "solv.gro"], d)
print("solvate:", r.returncode, r.stderr[-300:])
print("solv atoms:", open(d+"/solv.gro").readlines()[1].strip())
print("topol SOL:", [l.strip() for l in open(d+"/topol.top") if l.startswith("SOL")])
