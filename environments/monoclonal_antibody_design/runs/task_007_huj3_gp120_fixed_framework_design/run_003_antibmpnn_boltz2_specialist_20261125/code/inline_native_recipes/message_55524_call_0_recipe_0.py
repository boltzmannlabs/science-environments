from sci_tools import terminal
# Look at runtime README for plan format
r = terminal("ls /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ && echo '---README---' && find /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture -maxdepth 2 -iname '*.md' | head -20")
print(r["output"])
