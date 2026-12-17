import os, subprocess, time
RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
d = os.path.join(RUN, "sim", "parent_ph6")
# short benchmark: 2000 steps with GPU nb + GPU PME
mdp = d + "/bench.mdp"
open(mdp,"w").write("""integrator = md
dt = 0.002
nsteps = 2000
cutoff-scheme = Verlet
nstlist = 20
coulombtype = PME
rcoulomb = 1.2
rvdw = 1.2
pbc = xyz
constraints = h-bonds
tcoupl = v-rescale
tc-grps = System
tau-t = 0.1
ref-t = 310
nstenergy = 500
nstlog = 500
nstxout-compressed = 500
""")
r = subprocess.run([GMX,"grompp","-f","bench.mdp","-c","nvt.gro","-t","nvt.cpt","-p","topol.top","-o","bench.tpr","-maxwarn","5"],cwd=d,capture_output=True,text=True,timeout=300)
print("grompp",r.returncode, r.stderr[-200:])
t0=time.time()
r = subprocess.run([GMX,"mdrun","-s","bench.tpr","-deffnm","bench","-nb","gpu","-pme","gpu","-ntomp","6","-pin","on"],cwd=d,capture_output=True,text=True,timeout=1200)
dt=time.time()-t0
print("mdrun rc",r.returncode,"wall",round(dt,1),"s")
for line in open(d+"/bench.log"):
    if "Performance:" in line or "ns/day" in line:
        print(line.strip())
