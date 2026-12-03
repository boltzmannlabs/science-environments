import subprocess, time
# check what the generation process is doing (child procs, GPU)
r = subprocess.run("ps -eo pid,etime,cmd | grep -E 'Running_AntiBMPNN|protein_mpnn_run' | grep -v grep", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader", shell=True, capture_output=True, text=True)
print("GPU:", r2.stdout)
log = open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/generation.log").read()
print("log tail:", log[-400:])
