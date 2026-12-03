from sci_tools import terminal
print(terminal("find /home/boltzmann10/.sci -iname 'tool-contracts*.json' -o -iname 'tools.json' 2>/dev/null | grep -i boltz | sed -n '1,20p'; echo '--- plugin data ---'; find /home/boltzmann10/.sci/plugin-data/agent-plugin-boltzmann-07d90381 -maxdepth 2 -type f 2>/dev/null | sed -n '1,30p'")["output"])
