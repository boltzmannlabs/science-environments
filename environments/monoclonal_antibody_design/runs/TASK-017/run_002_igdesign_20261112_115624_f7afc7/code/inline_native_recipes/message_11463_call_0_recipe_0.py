from sci_tools import terminal
out = terminal("""cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
echo '=== 1n8z.yaml ==='; git show HEAD:configs/1n8z.yaml
echo '=== 5ngv.yaml ==='; git show HEAD:configs/5ngv.yaml""")
print(out["output"][:4000])
