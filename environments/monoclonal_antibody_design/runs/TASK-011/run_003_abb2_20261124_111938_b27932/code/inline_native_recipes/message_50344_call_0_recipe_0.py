import subprocess, json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# Check process_environment: does it sanitize conda vars? (The manual background launches needed env -u ...)
r=subprocess.run(['cat','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/process_environment.py'],capture_output=True,text=True)
print(r.stdout[:3000])