from sci_tools import terminal
import json
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
# Read READMEs referenced by user
o=terminal(f'find {ENV} -maxdepth 2 -iname "README*" -o -maxdepth 2 -iname "ENVIRONMENT_SPEC*" | sort')
print(o['output'])
