from sci_tools import terminal
out = terminal("""cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign
echo '=== setup.py ==='; cat setup.py
echo '=== environment.yml ==='; cat environment.yml""")
print(out["output"][:6000])
