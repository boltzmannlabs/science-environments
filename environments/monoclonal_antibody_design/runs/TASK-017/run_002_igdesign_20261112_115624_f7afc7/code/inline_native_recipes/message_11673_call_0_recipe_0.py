from sci_tools import terminal
out = terminal("""echo '=== checkpoint download progress ==='; ls -la /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/ 2>/dev/null
echo '=== conda env progress ==='; ls /home/boltzmann10/anaconda3/envs/ 2>/dev/null | grep -i igdesign || echo 'igdesign env not yet created'""")
print(out["output"][:1500])
