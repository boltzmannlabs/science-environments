from sci_tools import terminal
import json
from pathlib import Path
SA=Path("/home/boltzmann10/.sci/subagent-runs")
runs=[]
for p in SA.glob("sa-*.json"):
    try: runs.append(json.loads(p.read_text()))
    except: pass
ids=["sa-0-ffff8bd3","sa-1-d6fbc7a3","sa-0-99967fdd","sa-2-b5ed4c6f","sa-0-0d222c0c"]
for rid in ids:
    m=[r for r in runs if r.get("run_id")==rid]
    if not m:
        print(rid,"NOT FOUND in subagent-runs")
    else:
        r=m[0]
        print(rid,"specialist=",r.get("specialist"),"status=",r.get("status"),"parent_session_id=",r.get("parent_session_id"),"root_run_id=",r.get("root_run_id"))
print("\nAll sa records count:",len(runs))
