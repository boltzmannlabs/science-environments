from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"python3 {LEDGER} --root {ROOT} status")
import json
d=json.loads(r["output"])
print("COMPLETE:",d["completion"]["complete"],"REASONS:",d["completion"]["reasons"])
print("STAGES:",[(s["id"],s["state"]) for s in d["stages"]] if isinstance(d.get("stages"),list) else d.get("stages"))
print("REVIEWS:",d.get("reviews"))
