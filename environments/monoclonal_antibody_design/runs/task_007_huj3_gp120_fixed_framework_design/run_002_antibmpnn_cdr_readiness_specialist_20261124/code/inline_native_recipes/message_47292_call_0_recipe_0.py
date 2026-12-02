import subprocess
r = subprocess.run("grep -rn 'subagent' /home/boltzmann10/Agent-Scientist/sci_cli/main.py | head -10", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("ls /home/boltzmann10/Agent-Scientist/sci_cli/subcommands/ | grep -i 'sub\|agent'", shell=True, capture_output=True, text=True)
print(r2.stdout)
# check doctor for specialist repair
r3 = subprocess.run("grep -rn 'saved_specialists\|specialist' /home/boltzmann10/Agent-Scientist/sci_cli/subcommands/doctor.py 2>/dev/null | head", shell=True, capture_output=True, text=True)
print(r3.stdout)
