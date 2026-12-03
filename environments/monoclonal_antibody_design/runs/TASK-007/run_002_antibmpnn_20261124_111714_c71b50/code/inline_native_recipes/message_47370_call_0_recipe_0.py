import subprocess
r = subprocess.run("find /home/boltzmann10/MONOCLONAL_SUBAGENT -name 'native_helpers.py' 2>/dev/null; find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 2 -type d | head -20", shell=True, capture_output=True, text=True)
print(r.stdout)
