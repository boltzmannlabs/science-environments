from sci_tools import terminal
print(terminal("find /home/boltzmann10/.sci -maxdepth 3 -name 'state.db' -printf '%p %s\\n' 2>/dev/null | head -20")["output"])
print(terminal("find /home/boltzmann10/.sci -maxdepth 3 -type d -printf '%p\\n' 2>/dev/null | head -40")["output"])