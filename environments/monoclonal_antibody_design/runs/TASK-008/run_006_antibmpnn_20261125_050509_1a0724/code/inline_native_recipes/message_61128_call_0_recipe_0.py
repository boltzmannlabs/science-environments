from sci_tools import terminal
o=terminal("find /home/boltzmann10/MONOCLONAL_SUBAGENT -name 'native_helpers.py' 2>/dev/null | head")
print(o['output'])
