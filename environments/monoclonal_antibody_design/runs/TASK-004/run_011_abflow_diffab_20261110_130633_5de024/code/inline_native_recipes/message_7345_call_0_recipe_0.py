
import json
from sci_tools import terminal

# Find the tool contracts file
out = terminal("find /home/boltzmann10/Agent-Scientist/plugins/boltzmann -name 'tool-contracts.v1.json' 2>/dev/null | head -3")
print(out['output'])
