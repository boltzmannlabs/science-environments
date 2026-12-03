log = open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/generation.log").read()
idx = log.rfind("=== generation start ===")
print(log[idx:idx+1800])
import glob, os
run_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
for p in sorted(glob.glob(run_dir + "/02_generation/**/*", recursive=True)):
    if os.path.isfile(p):
        print(p.replace(run_dir, "."), os.path.getsize(p))
