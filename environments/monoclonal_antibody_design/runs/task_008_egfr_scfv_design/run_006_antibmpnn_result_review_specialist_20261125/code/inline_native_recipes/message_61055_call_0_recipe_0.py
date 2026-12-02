from sci_tools import terminal
import subprocess
# find native.py
o=terminal("find /home/boltzmann10 -name 'native.py' -path '*native_campaign*' 2>/dev/null | head; find /home/boltzmann10 -name 'native_helpers.py' 2>/dev/null | head")
print(o['output'])
o2=terminal("grep -n 'import native\\|from .* import' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py | head")
print(o2['output'])
