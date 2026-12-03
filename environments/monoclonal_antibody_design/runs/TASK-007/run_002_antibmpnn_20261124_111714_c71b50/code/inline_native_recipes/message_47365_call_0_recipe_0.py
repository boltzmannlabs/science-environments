import subprocess
r = subprocess.run("grep -n 'def \\|families' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/native_helpers.py 2>/dev/null | head -30; find /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture -name 'native_helpers.py' 2>/dev/null", shell=True, capture_output=True, text=True)
print(r.stdout)
