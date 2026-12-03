import json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
plan=json.load(open(ROOT/"execution_plan.json"))
prefix="run_001_huj3_cdr_fixed_framework_design/"
for s in plan["stages"]:
    if s["id"]=="S6_report":
        for a in s["inputs"]:
            if a.get("from_stage")=="S5_selection":
                a["path"]="08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/shortlist.csv"
open(ROOT/"execution_plan.json","w").write(json.dumps(plan,indent=1)+"\n")
byid={s["id"]:s for s in plan["stages"]}
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage"):
            outs={str((ROOT/x["path"]).resolve()) for x in byid[a["from_stage"]]["outputs"]}
            print(s["id"],"OK" if str((ROOT/a["path"]).resolve()) in outs else "FAIL")
