from sci_tools import terminal
import json
from pathlib import Path
# find controller module
out=terminal('find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 3 -name "*.py" | grep -i control | head')
print(out['output'])
out2=terminal('find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 3 -name "*.py" | head -40')
print(out2['output'])
