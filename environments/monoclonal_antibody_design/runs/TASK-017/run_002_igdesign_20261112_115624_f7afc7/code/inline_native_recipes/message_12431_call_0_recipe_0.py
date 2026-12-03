from sci_tools import terminal
out = terminal("""ls -R /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/examples/ 2>/dev/null | head -30
echo '=== README: reconstruction/benchmark mentions ==='
grep -n -iE 'reconstruct|temperature|benchmark|holdout' /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/README.md | head -20""")
print(out["output"][:3000])
