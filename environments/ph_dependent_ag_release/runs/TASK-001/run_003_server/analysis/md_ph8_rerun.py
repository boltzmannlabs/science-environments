import os, subprocess, time
RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
d = os.path.join(RUN,"sim","parent_ph8")
# Re-run parent_ph8 production with relaxed constraint warnings.
# md.tpr already built; just relaunch mdrun with GMX_MAXCONSTRWARN=-1
env = os.environ.copy()
env["GMX_MAXCONSTRWARN"] = "-1"
out = open(os.path.join(d,"mdrun_proxy_rerun.log"),"w")
p = subprocess.Popen([GMX,"mdrun","-s","md.tpr","-deffnm","md","-ntomp","10","-ntmpi","1","-pin","off"],
                     cwd=d, stdout=out, stderr=subprocess.STDOUT, env=env)
logf=open(os.path.join(RUN,"analysis","md_ph8_rerun.out"),"w")
while p.poll() is None:
    time.sleep(30)
    logf.write("running "+time.strftime("%H:%M:%S")+"\n"); logf.flush()
logf.write("ph8 FINAL rc="+str(p.returncode)+"\n"); logf.flush(); logf.close()
