from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY = "/home/boltzmann10/anaconda3/bin/python"
LDG = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Import workflow portfolio as plan
out = terminal(f'{PY} {LDG} --root {root} import-plan --file {root}/research/workflow_portfolio.md', timeout=120)
print("IMPORT-PLAN:", out["output"][:1500])

# Import research returns (records)
for f in ["antigen-researcher.json", "tool-scout.json", "benchmark-analyst.json", "workflow-scientist.json", "evidence-reviewer.json"]:
    out = terminal(f'{PY} {LDG} --root {root} import-return --file {root}/research/records/{f}', timeout=120)
    print(f"IMPORT {f}:", out["output"][:400])
    print()
