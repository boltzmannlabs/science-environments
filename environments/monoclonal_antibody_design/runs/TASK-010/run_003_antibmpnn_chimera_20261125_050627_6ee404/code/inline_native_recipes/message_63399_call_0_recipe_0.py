from sci_tools import terminal
import json
r=terminal(f"""
echo '=== launch.json (controller target) ==='; head -c 2500 /home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task10_subagent/launch.json
echo; echo '=== controller.before ==='; cat /home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task10_subagent/controller.before.json
""", timeout=30)
print(r["output"][:4000])
