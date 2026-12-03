import subprocess

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Stage IDs must be declared in the plan first — check the plan schema expected by import-plan
r = subprocess.run("sed -n '1,120p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/README.md", shell=True, capture_output=True, text=True)
print(r.stdout[:4000])
