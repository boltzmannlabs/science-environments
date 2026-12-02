from sci_tools import terminal
# The issue is that chain_id_dict needs to be keyed by PDB name, not just have a flat format.
# Let me check how the script creates chain_id_dict when using pdb_path
r = terminal("grep -B 5 -A 30 'if os.path.isfile(args.pdb_path)' /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py")
print(r["output"])
