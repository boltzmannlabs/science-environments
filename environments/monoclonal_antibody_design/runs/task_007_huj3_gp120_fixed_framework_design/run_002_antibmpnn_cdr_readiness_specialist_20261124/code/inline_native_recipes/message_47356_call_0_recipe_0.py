import subprocess
r = subprocess.run("grep -n 'import\\|def ' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py | head -25", shell=True, capture_output=True, text=True)
print(r.stdout)
