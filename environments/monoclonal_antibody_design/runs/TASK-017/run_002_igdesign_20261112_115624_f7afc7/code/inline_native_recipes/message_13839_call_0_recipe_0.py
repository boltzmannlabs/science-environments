from sci_tools import terminal
out = terminal(
 'CONF=$(find /home/boltzmann10/.sci/workspace/outputs/reference_utomilumab -name config.json | head -1); '
 'grep -o "mti\\|use_templates[^,}]*\\|num_msa[^,}]*\\|model_type[^,}]*" $CONF | head; echo ---; '
 'head -c 600 $CONF', timeout=30)
print(out["output"][:1200])
