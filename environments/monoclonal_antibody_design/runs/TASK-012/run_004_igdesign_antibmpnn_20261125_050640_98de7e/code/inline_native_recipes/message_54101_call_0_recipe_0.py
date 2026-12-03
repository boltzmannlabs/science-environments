from sci_tools import read_file
import json, glob
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
recs=glob.glob(f"{base}/research/records/*_record.json")
claims={}
for p in recs:
    try:
        d=json.loads("\n".join(l.split("|",1)[1] for l in read_file(p)["content"].splitlines()))
    except Exception as e:
        print("parse err",p,e); continue
    for f in d.get("findings",[]):
        fid=f.get("finding_id")
        claims[fid]={"claim":f.get("claim","")[:220],"severity":f.get("severity"),"basis":f.get("basis"),"status":d.get("status"),"worker":d.get("worker")}
print("TOTAL findings in leaf records:",len(claims))
for fid in sorted(claims):
    print(fid,"|",claims[fid]["severity"],"|",claims[fid]["claim"][:150])
