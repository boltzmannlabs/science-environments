from sci_tools import terminal
import json

root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
# Inspect run contents deeper
out = terminal(f"find {root}/run_001_ppiflow_antibmpnn_boltz2 -maxdepth 4 \\( -name '*.json' -o -name '*.md' -o -name '*.csv' -o -name '*.log' \\) | sort | head -120", timeout=60)
print(out["output"][:8000])
