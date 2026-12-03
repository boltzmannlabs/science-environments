import subprocess
# What does chat --create-if-missing / -c alias do about session identity? And does /new inside a chat alias keep the same alias with a fresh session?
r = subprocess.run("grep -rn 'create-if-missing\\|create_if_missing' /home/boltzmann10/Agent-Scientist/sci_cli/main.py /home/boltzmann10/Agent-Scientist/sci_cli/cli_agent_setup_mixin.py 2>/dev/null | head -10", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("grep -rn -A6 \"'/new'\" /home/boltzmann10/Agent-Scientist/sci_cli/slash.py 2>/dev/null | head -40; ls /home/boltzmann10/Agent-Scientist/sci_cli/ | grep -i slash", shell=True, capture_output=True, text=True)
print(r2.stdout)
