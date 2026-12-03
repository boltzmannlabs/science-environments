import subprocess
# Can a background chat alias be steered with a /new command? check slash_exec for 'new'
r = subprocess.run("grep -rn '\"new\"\\|'\\''new'\\''\\|/new' /home/boltzmann10/Agent-Scientist/sci_cli/slash_exec.py 2>/dev/null | head -10", shell=True, capture_output=True, text=True)
print("slash_exec:", r.stdout)
r2 = subprocess.run("grep -rln \"def .*new_session\\|'/new'\" /home/boltzmann10/Agent-Scientist/sci_cli/*.py | head", shell=True, capture_output=True, text=True)
print(r2.stdout)
# find chat command handler for /new
r3 = subprocess.run("grep -rn '/new' /home/boltzmann10/Agent-Scientist/sci_cli/chat_commands.py 2>/dev/null | head; ls /home/boltzmann10/Agent-Scientist/sci_cli/ | head -50", shell=True, capture_output=True, text=True)
print(r3.stdout)
