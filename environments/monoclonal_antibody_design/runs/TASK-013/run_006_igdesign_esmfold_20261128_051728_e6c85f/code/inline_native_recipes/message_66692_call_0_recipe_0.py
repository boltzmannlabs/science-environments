from sci_tools import terminal
print(terminal("grep -rl 'ag_crop_json' /home/boltzmann10 2>/dev/null | grep -v '\\.pkl' | head -40")["output"])
