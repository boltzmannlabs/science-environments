import json,os,re,hashlib
P="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/verified-original-five-returns.json"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
d=json.load(open(P))
os.makedirs(R+"/research/repair_returns",exist_ok=True)
for rec in d["records"]:
    s=rec["summary"]
    m=re.search(r"```json\s*(\{.*?\})\s*```",s,re.S)
    if m: sj=json.loads(m.group(1))
    else:
        try: sj=json.loads(s)
        except Exception:
            i=s.find("{"); sj=json.loads(s[i:s.rfind("}")+1])
    fs=sj.get("findings",[])
    arts=[]
    candidates=[]
    for a in (rec.get("artifacts") or []):
        candidates.append(a.get("path") if isinstance(a,dict) else a)
    candidates += [ap for ap in sj.get("artifact_paths",[]) if isinstance(ap,str)]
    for ap in candidates:
        if ap and os.path.isfile(ap) and not any(x["path"]==ap for x in arts):
            arts.append({"path":ap,"sha256":hashlib.sha256(open(ap,'rb').read()).hexdigest()})
    payload={"schema_version":"2.0","task_id":"task_014_fxi_igdesign_cdr_redesign",
             "run_id":"run_001_subagent_20261128T051639Z","native_run_id":rec["native_run_id"],
             "phase":"result_review" if "reviewer" in rec["worker"] else "research",
             "worker":rec["worker"],"status":"completed","scientific_execution_performed":False,
             "findings":fs,"artifacts":arts,"blockers":sj.get("blockers",[]),
             "next_action":"MAIN reconciles and executes qualified local structural evaluation"}
    out="%s/research/repair_returns/return_%s.json"%(R,rec["worker"])
    json.dump(payload,open(out,"w"),indent=1)
    print(rec["worker"],rec["native_run_id"],len(fs),"findings",len(arts),"artifacts",str(sj.get("verdict",""))[:30])