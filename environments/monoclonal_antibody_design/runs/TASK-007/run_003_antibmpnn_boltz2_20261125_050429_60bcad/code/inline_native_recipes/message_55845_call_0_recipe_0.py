import json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
plan=json.load(open(ROOT/"execution_plan.json"))
byid={s["id"]:s for s in plan["stages"]}
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage"):
            prod=byid[a["from_stage"]]
            outs={str((ROOT/x["path"]).resolve()) for x in prod["outputs"]}
            want=str((ROOT/a["path"]).resolve())
            print(f"{s['id']}: from {a['from_stage']} path={a['path']}")
            print(f"   want={want}")
            print(f"   outs={outs}")
            print("   MATCH" if want in outs else "   *** NO MATCH ***")
