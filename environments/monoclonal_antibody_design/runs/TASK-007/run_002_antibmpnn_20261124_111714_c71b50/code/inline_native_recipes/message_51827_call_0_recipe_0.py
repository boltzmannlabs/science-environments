import subprocess
r = subprocess.run("grep -n -A40 '\"stages\": \\[' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/README.md | head -60", shell=True, capture_output=True, text=True)
print(r.stdout)
