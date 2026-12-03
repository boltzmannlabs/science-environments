import subprocess
r = subprocess.run("grep -rn '_specialist_snapshot' /home/boltzmann10/Agent-Scientist/agent/*.py | grep -v specialist_runtime | head -20", shell=True, capture_output=True, text=True)
print(r.stdout)
