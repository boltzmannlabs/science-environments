from sci_tools import json_parse
import json
P="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/verified-original-five-returns.json"
d=json.load(open(P))
print("at",d["at"],"n_records",len(d["records"]))
for i,r in enumerate(d["records"]):
    print("\n===",i,r.get("worker"),"native",r.get("native_run_id"),"parent",r.get("parent_run_id"),"envelope_verified",r.get("native_envelope_verified"),"artifacts",len(r.get("artifacts",[])))
    s=r.get("summary","")
    try:
        sj=json.loads(s)
        print("  summary keys",list(sj.keys()))
        fs=sj.get("findings",[])
        print("  n_findings",len(fs),"ids",[f.get("finding_id") for f in fs][:15])
        print("  status",sj.get("status"),"verdict",sj.get("verdict"),"phase",sj.get("phase"))
    except Exception as e:
        print("  summary not pure JSON:",str(e)[:100],"len",len(s))
    print("  top-level keys",list(r.keys()))