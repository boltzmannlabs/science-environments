from sci_tools import terminal
C="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign"
r=terminal(f"head -40 {C}/controller.py && echo '=== launch.py imports ===' && head -30 {C}/launch.py")
print(r["output"][:3000])
