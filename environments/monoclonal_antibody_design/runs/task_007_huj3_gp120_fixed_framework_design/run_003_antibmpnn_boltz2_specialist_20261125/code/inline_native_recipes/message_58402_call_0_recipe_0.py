from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
d=json.loads(open(f"{ROOT}/monitor/latest.json").read())
print("TOP KEYS:",list(d.keys()))
for k in ["action","closure","completion","reasons"]:
    if k in d:
        print(f"\n{k}:",json.dumps(d[k],indent=1)[:2000])
# What roles did routes compute missing, and are the ledger returns in delivered_run_ids?
print("\ndelivered_run_ids:",d["routing"].get("delivered_run_ids"))
print("edges run_ids:",[(e["run_id"],e["specialist"],e["status"]) for e in d["routing"]["edges"]])
