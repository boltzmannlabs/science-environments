from sci_tools import read_file, terminal
# Look at how checkpoints are loaded
out = terminal("""grep -rn 'torch.load\\|load_state_dict\\|from_pretrained\\|ckpt' /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/model_wrapper.py /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/inference_utils.py /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/predict.py 2>/dev/null | head -30""")
print(out["output"][:3000])
