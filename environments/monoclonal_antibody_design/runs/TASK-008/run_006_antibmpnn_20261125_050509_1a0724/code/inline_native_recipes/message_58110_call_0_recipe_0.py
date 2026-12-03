from sci_tools import terminal
import json, os

env = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
out = terminal(f"find {env} -maxdepth 4 -type d -name 'run_00*' | sort")
print(out["output"])
out2 = terminal(f"find {env} -maxdepth 5 -path '*egfr*' -o -maxdepth 5 -name '*cet*' | sort | head -50")
print(out2["output"])
