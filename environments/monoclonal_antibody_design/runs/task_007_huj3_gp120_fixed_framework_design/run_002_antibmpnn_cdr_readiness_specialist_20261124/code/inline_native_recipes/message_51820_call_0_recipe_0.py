import subprocess
r = subprocess.run("sed -n '120,240p' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/README.md", shell=True, capture_output=True, text=True)
print(r.stdout[:4500])
