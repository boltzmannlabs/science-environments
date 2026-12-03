from sci_tools import terminal
# The chain_id_jsonl format is wrong - it should be keyed by PDB name.
# Let me check what format the script expects by looking at how it's used
r = terminal("grep -A 20 'chain_id_dict' /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py | head -30")
print(r["output"])
