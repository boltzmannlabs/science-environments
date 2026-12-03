import subprocess
r = subprocess.run("grep -n -B5 -A30 \"'/new'\" /home/boltzmann10/Agent-Scientist/sci_cli/cli_session_mixin.py | head -70", shell=True, capture_output=True, text=True)
print(r.stdout)
