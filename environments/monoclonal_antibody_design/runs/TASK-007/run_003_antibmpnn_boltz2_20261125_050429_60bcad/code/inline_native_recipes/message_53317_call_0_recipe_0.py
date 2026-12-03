from sci_tools import terminal
# The generation failed because AntiBMPNN hardcodes the model path. I need to fix this.
# Let me write a corrected generation script and run it.

# First, let me check if the ProteinMPNN script also has a hardcoded path
r = terminal("grep -n 'path_to_model_weights\\|model_folder_path\\|checkpoint_path' /home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py")
print(r["output"])
