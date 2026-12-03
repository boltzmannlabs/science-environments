from sci_tools import terminal
# The ProteinMPNN script uses --position_list (a string of positions) not --fixed_positions_jsonl
# Let me check the argument parser again
r = terminal("grep -n 'position_list\\|fixed_positions' /home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py | head -10")
print(r["output"])
