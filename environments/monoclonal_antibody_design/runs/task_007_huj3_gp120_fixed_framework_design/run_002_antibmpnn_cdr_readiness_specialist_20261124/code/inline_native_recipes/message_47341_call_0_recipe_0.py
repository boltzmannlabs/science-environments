import subprocess
r = subprocess.run("grep -n 'def ' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/native.py", shell=True, capture_output=True, text=True)
print(r.stdout)
