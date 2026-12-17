import os, subprocess, time

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SYSTEMS = ["parent_ph6","parent_ph8","fixed_ph6","fixed_ph8"]

# Uniform proxy production: 500 ps, 0.2 ps cadence, 310 K, fixed-charge (NOT constant-pH)
MDP = """integrator = md
dt = 0.002
nsteps = 250000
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
nstenergy = 1000
nstlog = 1000
nstxout-compressed = 100
compressed-x-grps = System
"""
mdp = os.path.join(RUN,"mdp","md_proxy.mdp")
open(mdp,"w").write(MDP)

def run(cmd,cwd,to=7200):
    return subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=to)

logf = open(os.path.join(RUN,"analysis","md_all.out"),"w")
# grompp all first
for name in SYSTEMS:
    d=os.path.join(RUN,"sim",name)
    r=run([GMX,"grompp","-f",mdp,"-c","em.gro","-p","topol.top","-o","md.tpr","-maxwarn","5"],d)
    logf.write(name+" grompp "+str(r.returncode)+"\n"); logf.flush()
    if r.returncode!=0: logf.write(r.stderr[-300:]+"\n"); logf.flush()

# launch all four mdrun in parallel
procs={}
for name in SYSTEMS:
    d=os.path.join(RUN,"sim",name)
    out=open(os.path.join(d,"mdrun_proxy.log"),"w")
    procs[name]=subprocess.Popen([GMX,"mdrun","-s","md.tpr","-deffnm","md","-ntomp","10","-ntmpi","1","-pin","off"],cwd=d,stdout=out,stderr=subprocess.STDOUT)

while any(p.poll() is None for p in procs.values()):
    time.sleep(30)
    status=" ".join("%s=%s"%(n,p.poll()) for n,p in procs.items())
    logf.write("STATUS "+status+" "+time.strftime("%H:%M:%S")+"\n"); logf.flush()

for name,p in procs.items():
    logf.write(name+" FINAL rc="+str(p.returncode)+"\n"); logf.flush()
logf.write("ALL_PROXY_MD_DONE\n"); logf.flush()
logf.close()
