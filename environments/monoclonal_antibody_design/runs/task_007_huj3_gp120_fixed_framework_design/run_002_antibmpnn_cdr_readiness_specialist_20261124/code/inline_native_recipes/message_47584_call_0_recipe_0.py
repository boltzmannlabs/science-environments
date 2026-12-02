import subprocess
r = subprocess.run("grep -rn \"/new\" /home/boltzmann10/Agent-Scientist/sci_cli/cli_session_mixin.py | head -10", shell=True, capture_output=True, text=True)
print(r.stdout)
