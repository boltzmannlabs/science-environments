from sci_tools import terminal
# Check available model weights
r = terminal("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/ 2>/dev/null && echo '---PMPNN---' && ls /home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights/ 2>/dev/null && echo '---PMPNN RUN---' && head -30 /home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py && echo '---PMPNN HELPER---' && head -20 /home/boltzmann10/feb_work/ProteinMPNN/helper_scripts/parse_multiple_chains.py")
print(r["output"])
