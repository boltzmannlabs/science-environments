from sci_tools import terminal
# Let me look at how chain_id_dict is used in tied_featurize
r = terminal("grep -B 5 -A 20 'def tied_featurize' /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/protein_mpnn_utils.py | head -40")
print(r["output"])
