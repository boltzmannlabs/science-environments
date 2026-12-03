from sci_tools import terminal
out = terminal("""cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
echo '=== top ==='; ls
echo '=== src ==='; find src -maxdepth 2 -type f | head -50
echo '=== pdb/structures ==='; find . -maxdepth 3 -iname '*.pdb' -o -maxdepth 3 -iname '*.cif' -o -maxdepth 3 -iname '*structure*' | head -30
echo '=== configs ==='; ls configs/ 2>/dev/null | head
echo '=== data ==='; ls data/ | head -30""")
print(out["output"][:5000])
