from sci_tools import terminal
# find the pkl consumer that reads ag_crop_json key - search binaries via strings is unreliable; grep py for 'ag_crop'
print(terminal("grep -rl 'ag_crop' /home/boltzmann10/MONOCLONAL_SUBAGENT /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src /home/boltzmann10/new_agent_scienece_env/antibody_design 2>/dev/null | grep '\\.py$' | head -40")["output"])
