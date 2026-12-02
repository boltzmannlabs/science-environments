import subprocess
# Any CLI subcommand that re-persists specialists into a live/old session?
r = subprocess.run("grep -rn 'add_parser\\|subcommand' /home/boltzmann10/Agent-Scientist/sci_cli/main.py 2>/dev/null | head -40", shell=True, capture_output=True, text=True)
print(r.stdout[:3000])
r2 = subprocess.run("grep -rn '_usage_anchor' /home/boltzmann10/Agent-Scientist --include='*.py' | head -8", shell=True, capture_output=True, text=True)
print(r2.stdout)
