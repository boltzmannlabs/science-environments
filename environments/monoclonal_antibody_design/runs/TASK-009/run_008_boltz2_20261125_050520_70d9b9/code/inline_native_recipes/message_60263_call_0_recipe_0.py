import json, glob, os
files = glob.glob("/home/boltzmann10/.sci/subagent-runs/*.json")
rows=[]
for f in files:
    try: d=json.load(open(f))
    except: continue
    root=d.get("root_run_id") or ""
    goal=(d.get("goal") or "")
    session=d.get("session_id") or ""
    sid=os.path.basename(f).replace(".json","")
    # task9 family: root sa-0-280bb057 OR goal mentions TREM2 OR resume parent sessions
    trem2 = "trem2" in goal.lower()
    fam = root=="sa-0-280bb057"
    ps = d.get("parent_session_id") or ""
    sess9 = any(x in ps for x in ["20261125_054153","20261125_061313","20261125_050520","20261125_084715","20261125_112812","20261125_113414","20261125_115436","20261125_120011"])
    if trem2 or fam or sess9:
        rows.append(dict(id=sid, status=d.get("status"), spec=d.get("specialist"), root=root,
                         parent=d.get("parent_run_id"), session=session, psession=ps,
                         exit=d.get("exit_reason"), goal=goal[:110].replace("\n"," "),
                         summary=(d.get("summary") or "")[:200].replace("\n"," ")))
rows.sort(key=lambda r:(r["session"] or ""))
import io
out=io.StringIO()
for r in rows:
    out.write(f"{r['id']} | {r['status']} | {r['spec']} | root={r['root']} parent={r['parent']} | sess={r['session']} psess={r['psession']} | exit={r['exit']}\n  GOAL: {r['goal']}\n  SUM: {r['summary']}\n")
print(out.getvalue())
print("TOTAL task9-ish runs:", len(rows))
