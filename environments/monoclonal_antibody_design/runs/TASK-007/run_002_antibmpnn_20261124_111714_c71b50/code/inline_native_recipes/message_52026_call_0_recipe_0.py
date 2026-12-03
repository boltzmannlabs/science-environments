# The log shown is from the FIRST attempt (log is appended). The newest run may have gotten further.
# The out_dir structure: boltz writes to <out_dir>/<input_name>/... Let me check what manifest says and whether 'huJ3parent' dir exists
import subprocess, json, os
base = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/boltz2_parent"
r = subprocess.run(f"find {base} -maxdepth 3", shell=True, capture_output=True, text=True)
print(r.stdout)
print(open(base + "/boltz_results_parent/processed/manifest.json").read())
# check newest log lines
log = open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/p1_boltz2_parent.log").read()
print("\nLAST RUN SECTION:")
idx = log.rfind("=== P1 start ===")
print(log[idx:idx+800])
