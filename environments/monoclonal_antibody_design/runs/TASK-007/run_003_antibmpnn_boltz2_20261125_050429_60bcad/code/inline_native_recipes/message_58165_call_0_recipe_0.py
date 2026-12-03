from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
for f in ["monitor/controller-state.json","monitor/latest.json"]:
    r=terminal(f"cat {ROOT}/{f} 2>/dev/null || echo MISSING")
    print(f"=== {f} ===")
    try:
        d=json.loads(r["output"])
        print(json.dumps(d,indent=1)[:4000])
    except Exception:
        print(r["output"][:1500])
