import json
p = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/execution/plan.json"
plan = json.load(open(p))
fixed = 0
for s in plan["stages"]:
    new = []
    for o in s["outputs"]:
        if isinstance(o, str):
            new.append({"path": o}); fixed += 1
        else:
            new.append(o)
    s["outputs"] = new
json.dump(plan, open(p, "w"), indent=1)
print("fixed", fixed, "string outputs; stages:", len(plan["stages"]))

import sys
sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
import ledger
L = ledger.Ledger("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
try:
    r = L.import_plan(plan)
    print("import_plan ->", r)
except Exception as e:
    print("ERROR:", e)