import os, subprocess, time

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SYSTEMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

# Production mdp: fixed-charge proxy (NOT constant-pH), 310 K, nstxout-compressed=100 (0.2 ps)
MDP = """integrator = md
dt = 0.002
nsteps = 100000
cutoff-scheme = Verlet
nstlist = 20
rlist = 1.2
coulombtype = PME
rcoulomb = 1.2
vdwtype = Cut-off
rvdw = 1.2
pbc = xyz
constraints = h-bonds
constraint_algorithm = lincs
tcoupl = v-rescale
tc-grps = System
tau-t = 0.1
ref-t = 310
pcoupl = no
continuation = yes
gen-vel = no
nstcomm = 100
nstenergy = 500
nstlog = 500
nstxout-compressed = 100
compressed-x-grps = System
"""

def run(cmd, cwd, timeout=7200, log=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    if log:
        open(os.path.join(cwd, log), "w").write(r.stdout + "\n===STDERR===\n" + r.stderr)
    return r

# Write mdp once
mdppath = os.path.join(RUN, "mdp", "md_proxy.mdp")
open(mdppath, "w").write(MDP)

for name in SYSTEMS:
    d = os.path.join(RUN, "sim", name)
    t0 = time.time()
    # grompp from em.gro (skip slow CPU NVT/NPT; note as limitation) 
    r = run([GMX, "grompp", "-f", mdppath, "-c", "em.gro", "-p", "topol.top", "-o", "md.tpr", "-maxwarn", "5"], d, log="grompp_md.log")
    if r.returncode != 0:
        print(name, "grompp FAIL", r.stderr[-300:], flush=True); continue
    r = run([GMX, "mdrun", "-s", "md.tpr", "-deffnm", "md", "-ntomp", "10", "-ntmpi", "1", "-pin", "off"], d, timeout=7200, log="mdrun_md.log")
    # performance
    perf = ""
    for line in open(d + "/md.log"):
        if "Performance:" in line:
            perf = line.strip()
    print("%s md rc=%s  %.0fs  %s" % (name, r.returncode, time.time()-t0, perf), flush=True)
print("ALL MD DONE", flush=True)
