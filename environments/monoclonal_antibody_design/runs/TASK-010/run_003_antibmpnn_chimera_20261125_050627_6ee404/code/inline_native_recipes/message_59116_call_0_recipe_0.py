from sci_tools import terminal
r = terminal("""
find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 3 -name '*.py' | grep -iE 'controller|native_helpers|routing' | head -30
echo '=== grep flag string ==='
grep -rn 'no_native_result_review_after_current_stage_validation' /home/boltzmann10/MONOCLONAL_SUBAGENT/ /home/boltzmann10/Agent-Scientist/ 2>/dev/null | head -20
""", timeout=30)
print(r["output"][:4000])
