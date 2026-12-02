import subprocess
r = subprocess.run("grep -rn 'def \\|add_argument' /home/boltzmann10/Agent-Scientist/sci_cli/subcommands/import_agent.py | head -30", shell=True, capture_output=True, text=True)
print(r.stdout[:2000])
# search chat UI slash commands for subagent management
r2 = subprocess.run("grep -rn \"'/subagents'\\|/subagents\" /home/boltzmann10/Agent-Scientist/sci_cli/*.py /home/boltzmann10/Agent-Scientist/agent/*.py 2>/dev/null | head -10", shell=True, capture_output=True, text=True)
print(r2.stdout)
