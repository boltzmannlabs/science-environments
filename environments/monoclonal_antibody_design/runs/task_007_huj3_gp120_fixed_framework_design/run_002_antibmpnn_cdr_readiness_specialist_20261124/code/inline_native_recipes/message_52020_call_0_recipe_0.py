log = open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/logs/p1_boltz2_parent.log").read()
# find the processing section
i = log.find("Processing 1 inputs")
print(log[i:i+1500] if i >= 0 else "not found")
import subprocess
r = subprocess.run("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation/boltz2_parent -type f | head -20", shell=True, capture_output=True, text=True)
print(r.stdout)
