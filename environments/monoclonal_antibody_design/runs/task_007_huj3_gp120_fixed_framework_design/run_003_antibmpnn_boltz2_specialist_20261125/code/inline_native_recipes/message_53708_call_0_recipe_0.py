from sci_tools import terminal
# The ProteinMPNN script has a different issue with fixed_positions_dict.
# Let me check how it expects the fixed_positions_jsonl format
r = terminal("sed -n '25,50p' /home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py")
print(r["output"])
