from sci_tools import terminal
# Find where boltz main.py decides MSA requirement
r = terminal("grep -n 'Missing MSA' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/main.py", timeout=30)
print(r["output"])
# Read the relevant context
r = terminal("sed -n '560,640p' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/main.py", timeout=30)
print(r["output"][:5000])
