from sci_tools import terminal, read_file
out = terminal("""cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
echo '=== download_ckpts.sh ==='; cat download_ckpts.sh
echo '=== README (head) ==='; head -80 README.md
echo '=== predict.py head ==='; head -100 predict.py""")
print(out["output"][:8000])
