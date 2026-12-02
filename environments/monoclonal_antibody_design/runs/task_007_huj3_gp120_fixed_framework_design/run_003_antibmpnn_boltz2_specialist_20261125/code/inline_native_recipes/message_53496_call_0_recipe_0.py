from sci_tools import terminal
# Let me look at the full main function to understand how pdb_path is handled
r = terminal("sed -n '55,170p' /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py")
print(r["output"][:8000])
