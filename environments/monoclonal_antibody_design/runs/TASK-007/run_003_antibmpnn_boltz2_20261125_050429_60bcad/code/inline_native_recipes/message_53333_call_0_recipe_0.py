from sci_tools import terminal
# AntiBMPNN hardcodes path_to_model_weights='../antibmpnn_model_weights' at line 41
# ProteinMPNN correctly uses args.path_to_model_weights
# 
# For AntiBMPNN, the script is run from its own directory, so '../antibmpnn_model_weights' 
# resolves to the parent directory's antibmpnn_model_weights. Let me check:
# Script is at: /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py
# If run from that dir, '../antibmpnn_model_weights' = /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn_model_weights
# But the weights are at: /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/

r = terminal("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn_model_weights/ 2>/dev/null || echo 'NOT FOUND at parent level' && echo '---' && ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/ 2>/dev/null | head -5")
print(r["output"])
