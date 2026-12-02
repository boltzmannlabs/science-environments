import json
p = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/execution/plan.json"
plan = json.load(open(p))
for s in plan["stages"]:
    for a in s["inputs"]:
        if a.get("from_stage") and a["from_stage"] not in s["depends_on"]:
            print("FIX:", s["id"], "add dep", a["from_stage"], "for", a["path"])
            s["depends_on"].append(a["from_stage"])
json.dump(plan, open(p, "w"), indent=1)

import sys
sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
import ledger
L = ledger.Ledger("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
try:
    r = L.import_plan(plan)
    print("import_plan ->", r)
except Exception as e:
    print("ERROR:", e)