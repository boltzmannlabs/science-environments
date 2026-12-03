from sci_tools import terminal, web_extract
import os

# Check environment directory layout
r = terminal('find /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design -maxdepth 3 -type d | sort')
print(r['output'][:3000])
