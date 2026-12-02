from sci_tools import terminal
for root in ["/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design",
             "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design"]:
    print("=== ",root)
    print(terminal("find %s -maxdepth 3 -iname '*task_016*' -printf '%%y %%p\\n' | head -20"%root)["output"])
print("=== search ABB2 code in antibody src trees ===")
print(terminal("find /home/boltzmann10 -path '*/antibody_design/src/*' -type f \\( -iname '*abb*' -o -iname '*scrmsd*' \\) 2>/dev/null | head -40")["output"])