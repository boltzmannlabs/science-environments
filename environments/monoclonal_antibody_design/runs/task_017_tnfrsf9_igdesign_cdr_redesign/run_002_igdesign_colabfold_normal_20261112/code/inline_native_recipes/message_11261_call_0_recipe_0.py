from sci_tools import terminal

out = terminal("""cd /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign && git rev-parse HEAD 2>/dev/null; git status --short | head -5; echo '---DATA---'; ls data/ 2>/dev/null | head -40""")
print(out["output"][:3000])
