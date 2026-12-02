from sci_tools import terminal, search_files

# Check for existing IgDesign task work in src and results
out = terminal("find /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design -maxdepth 3 -path '*task_01*' -not -path '*/.git/*' | sort")
print(out["output"][:4000])
