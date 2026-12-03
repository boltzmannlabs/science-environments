from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
C="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign"
# Find target config and how known_session_ids is defined
r=terminal(f"grep -rn 'known_session_ids\\|families\\|target' {C}/controller.py | head -30 && echo '=== CONFIG FILES ===' && find {C} -maxdepth 2 -name '*.json' -o -name '*.yaml' -o -name '*.py' | head -30")
print(r["output"][:4000])
