from sci_tools import terminal
# Check if path_to_model_weights is used from args or hardcoded
r = terminal("grep -n 'path_to_model_weights\\|model_folder_path\\|checkpoint_path' /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py")
print(r["output"])
