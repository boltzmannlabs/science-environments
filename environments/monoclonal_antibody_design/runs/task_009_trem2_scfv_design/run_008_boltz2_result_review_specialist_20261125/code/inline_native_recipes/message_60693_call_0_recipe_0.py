import json, glob, os
for f in ["/home/boltzmann10/.sci/subagent-runs/sa-0-67504602.json"]:
    d=json.load(open(f))
    print("id",os.path.basename(f),"status",d.get("status"),"spec",d.get("specialist"),"root",d.get("root_run_id"),"parent",d.get("parent_run_id"))
    print("goal",(d.get("goal") or "")[:500])
    print("summary",(d.get("summary") or "")[:800])
    print("keys",list(d.keys())[:30])
