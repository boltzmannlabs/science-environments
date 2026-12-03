import json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
plan=json.load(open(ROOT/"execution_plan.json"))
# Fix by matching each from_stage input to the producer's actual output path prefix
byid={s["id"]:s for s in plan["stages"]}
prefix="run_001_huj3_cdr_fixed_framework_design/"
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage"):
            p=a["path"]
            if not p.startswith(prefix):
                a["path"]=prefix+p
open(ROOT/"execution_plan.json","w").write(json.dumps(plan,indent=1)+"\n")
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage"):
            outs={str((ROOT/x["path"]).resolve()) for x in byid[a["from_stage"]]["outputs"]}
            want=str((ROOT/a["path"]).resolve())
            print(s["id"],a["path"],"OK" if want in outs else "FAIL")
