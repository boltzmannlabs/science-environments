import os, glob

prep = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"
# check outputs
for p in glob.glob(prep + "/boltz2_parent/**/*", recursive=True):
    if os.path.isfile(p):
        print(p.replace(prep, "."), os.path.getsize(p))
log = open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/p1_boltz2_parent.log").read()
print("\nLOG TAIL:")
print(log[-1500:])
