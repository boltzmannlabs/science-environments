from sci_tools import terminal
# Find a python with Bio
r = terminal("for p in /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python; do $p -c 'import Bio; print(\"$p\", Bio.__version__)' 2>/dev/null; done")
print(r["output"])
