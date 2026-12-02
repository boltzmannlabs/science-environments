import json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
plan=json.load(open(ROOT/"execution_plan.json"))
prefix="run_001_huj3_cdr_fixed_framework_design/"
fixes={
 "S4_properties": [("03_validity/validity_report.json", prefix+"03_validity/validity_report.json")],
 "S5_selection": [("04_properties/property_predictions.csv", prefix+"04_properties/property_predictions.csv")],
 "S6_report": [("04_properties/property_predictions.csv", prefix+"04_properties/property_predictions.csv")],
}
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage") and a["from_stage"] in fixes:
            for old,new in fixes[a["from_stage"]]:
                if a["path"]==old:
                    a["path"]=new
open(ROOT/"execution_plan.json","w").write(json.dumps(plan,indent=1)+"\n")
# verify
byid={s["id"]:s for s in plan["stages"]}
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage"):
            outs={str((ROOT/x["path"]).resolve()) for x in byid[a["from_stage"]]["outputs"]}
            want=str((ROOT/a["path"]).resolve())
            print(s["id"],"OK" if want in outs else "FAIL")
