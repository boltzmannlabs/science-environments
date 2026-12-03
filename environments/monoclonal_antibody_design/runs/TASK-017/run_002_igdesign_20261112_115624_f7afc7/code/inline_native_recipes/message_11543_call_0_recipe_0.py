from sci_tools import terminal
out = terminal("""grep -A5 'IUPAC_CODES' /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src/igdesign/tokenization.py | head -10""")
print(out["output"])
