from sci_tools import terminal
base = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
out = terminal(f"find {base} -maxdepth 2 -iname 'README*' -o -iname 'ENVIRONMENT_SPEC*' | sort", timeout=60)
print(out["output"][:4000])
