from sci_tools import terminal
print(terminal("find /home/boltzmann10/.sci -path '*boltzmann*' -iname '*.json' 2>/dev/null | grep -iE 'catalog|contract|tool' | sed -n '1,60p'; echo '---- plugin dirs ----'; find /home/boltzmann10/.sci -maxdepth 4 -type d -iname '*boltzmann*' 2>/dev/null | sed -n '1,40p'")["output"])
