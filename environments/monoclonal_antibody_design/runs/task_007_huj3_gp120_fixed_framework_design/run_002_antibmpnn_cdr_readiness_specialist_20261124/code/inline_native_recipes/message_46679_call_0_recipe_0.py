import subprocess
r = subprocess.run("grep -rn '_specialist_snapshot\|specialist_snapshot' /home/boltzmann10/Agent-Scientist/agent/ /home/boltzmann10/Agent-Scientist/sci_cli/ --include='*.py' | grep -v 'getattr' | head -20", shell=True, capture_output=True, text=True)
print(r.stdout)
