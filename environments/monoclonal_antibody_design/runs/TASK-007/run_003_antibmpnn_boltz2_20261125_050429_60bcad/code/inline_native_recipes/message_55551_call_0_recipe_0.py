from sci_tools import terminal
# Read ENVIRONMENT_SPEC.md and READMEs under antibody_design
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
r = terminal(f"find {base} -maxdepth 2 -iname 'README*' -o -iname 'ENVIRONMENT_SPEC.md' | sort")
print(r["output"])
