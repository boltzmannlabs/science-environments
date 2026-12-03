import subprocess, json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# Check the runner: does it skip work when outputs exist?
r=subprocess.run(['sed','-n','1,50p','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/runner.py'],capture_output=True,text=True)
print(r.stdout)