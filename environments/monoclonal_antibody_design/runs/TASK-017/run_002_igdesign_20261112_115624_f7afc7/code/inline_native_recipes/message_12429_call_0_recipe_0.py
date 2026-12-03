from sci_tools import terminal
out = terminal("""ls /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/configs/
echo '===== 1n8z.yaml ====='; cat /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/configs/1n8z.yaml 2>/dev/null
echo '===== reconstruction-related files ====='
ls /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ | head -30""")
print(out["output"][:4000])
