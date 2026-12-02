import json, os, glob
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
# Look for Boltz2 submission settings (seed/samples/refinement)
for p in glob.glob(E+"/**/boltz2_submission_bodies.json",recursive=True)+glob.glob(E+"/**/boltz2_submission_records.json",recursive=True):
    s=open(p).read()
    print("="*15,p.split("/")[-2:], "bytes",len(s))
    print(s[:2500])
