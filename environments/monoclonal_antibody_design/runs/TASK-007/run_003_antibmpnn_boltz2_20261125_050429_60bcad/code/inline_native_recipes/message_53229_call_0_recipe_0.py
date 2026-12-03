from sci_tools import terminal
# Check the AntiBMPNN run script to understand the correct argument names
r = terminal("head -80 /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py")
print(r["output"][:5000])
