from sci_tools import terminal
out = terminal("""ls -R /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/ | head -40""")
print(out["output"][:1500])
