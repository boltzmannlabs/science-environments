from sci_tools import terminal
# Check the argument parser for AntiBMPNN
r = terminal("grep -n 'add_argument' /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py")
print(r["output"])
