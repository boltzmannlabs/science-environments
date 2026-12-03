import json, glob, os
files = glob.glob("/home/boltzmann10/.sci/subagent-runs/sa-*.json")
rows=[]
for f in files:
    try:
        d=json.load(open(f))
    except Exception as e:
        rows.append((os.path.basename(f),"PARSE_ERR",str(e)))
        continue
    # gather keys
    status=d.get("status")
    spec=d.get("specialist") or d.get("name")
    goal=(d.get("goal") or d.get("task") or "")
    if isinstance(goal,dict): goal=str(goal)
    goal=goal[:90].replace("\n"," ")
    ps=d.get("parent_session_id")
    root=d.get("root_run_id")
    pr=d.get("parent_run_id")
    sid=d.get("session_id")
    ex=d.get("exit_reason")
    rows.append((os.path.basename(f),status,spec,ex,sid,ps,root,pr,goal))
rows.sort(key=lambda r:r[0])
for r in rows:
    print(" | ".join(str(x) for x in r[:8]))
    print("    GOAL:", r[8])
