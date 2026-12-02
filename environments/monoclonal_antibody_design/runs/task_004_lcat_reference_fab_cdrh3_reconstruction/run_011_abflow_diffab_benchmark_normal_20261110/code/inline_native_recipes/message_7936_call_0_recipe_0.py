
from sci_tools import terminal
out = terminal("grep -rn 'Invalid record id' /home/boltzmann10/anaconda3/lib/python3.12/site-packages/boltz/ | head -5")
print(out['output'])
out = terminal("grep -rn 'record_id' /home/boltzmann10/anaconda3/lib/python3.12/site-packages/boltz/data/dataloader.py 2>/dev/null | head -20")
print(out['output'])
