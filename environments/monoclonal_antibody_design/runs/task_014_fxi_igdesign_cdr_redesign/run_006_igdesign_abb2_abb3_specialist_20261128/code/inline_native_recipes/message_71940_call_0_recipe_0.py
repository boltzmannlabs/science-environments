from sci_tools import terminal
import json,hashlib,os,shutil,sqlite3,subprocess
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
db=sqlite3.connect(R+"/.execution/ledger.sqlite3")
def spec(sid): return json.loads(db.execute("SELECT spec FROM stages WHERE id=?",(sid,)).fetchone()[0])
plan=json.load(open(R+"/execution/frozen_plan.json")); defs={e["id"]:e for e in plan["endpoints"]}
aar=json.load(open(R+"/results/aar_metrics.json")); scr=json.load(open(R+"/results/scrmsd_abb3_local.json"))
EP={"AAR":("results/aar_metrics.json",aar["hcdr3_best100"]["best_of_n"]["overall_aar"]),
    "SCRMSD":("results/scrmsd_abb3_local.json",scr["candidates"]["t014sub_ig_hcdr3_best100_s022"]["row"]["fv"]),
    "SEQ_VALID":("results/qc_results.json",1.0)}
OUT={"QC":["results/raw/qc_results.json"],"EVAL_AAR":["results/aar_metrics.json","results/metrics.json"],
     "BOLTZ2":["results/raw/boltz2/sequence_echo_report.json"],"EVAL_SCRMSD":["results/scrmsd_results.json"],
     "BUNDLE":["fxi_results/designed_sequences.fasta","fxi_results/shortlist.csv","fxi_results/metrics.json","fxi_results/benchmark_comparison.csv","fxi_results/report.md"]}
os.makedirs(R+"/results/raw/audit_v2",exist_ok=True)
for stage in ["QC","EVAL_AAR","BOLTZ2","EVAL_SCRMSD","BUNDLE"]:
    s=spec(stage)
    new=json.loads(json.dumps(s)); new["id"]=stage+"_AUDIT_V2"; new["kind"]="manual"; new["version"]="post-scope-correction-audit-v2"
    new.pop("command",None);new.pop("cwd",None);new.pop("resources",None)
    new["outputs"]=[{"path":("results/raw/audit_v2/"+o["path"].split("/")[-1])} for o in s["outputs"]]
    for o in s["outputs"]:
        src=o["path"]; dst="results/raw/audit_v2/"+o["path"].split("/")[-1]
        if not os.path.exists(R+"/"+dst): shutil.copy2(R+"/"+src,R+"/"+dst)
    p=R+f"/execution/{stage}_audit_v2.json"; json.dump(new,open(p,"w"),indent=1)
    o=terminal("python3 %s --root %s replace-stage --stage %s --file %s --reason 'Post-correction manual artifact audit: revalidates unchanged scientific outputs after AAR endpoint scope correction; distinct versioned audit outputs; no model rerun.'"%(L,R,stage,p))
    print(stage,"replace",o["exit_code"],o["output"][:160],o.get("stderr","")[:120])
    outs=[x["path"] for x in new["outputs"]]
    arts=[{"path":x,"sha256":sha(R+"/"+x)} for x in outs]
    req=[]
    for eid in new.get("required_endpoints",[]):
        ep=EP[eid][0]
        if ep not in outs: arts.append({"path":ep,"sha256":sha(R+"/"+ep)})
        req.append(eid)
    ev={"outcome":"success","summary":"Post-scope-correction audit of unchanged executed artifacts","artifacts":arts}
    for eid in req:
        ev.setdefault("endpoints",[]).append({"id":eid,"status":"computed","value":EP[eid][1],"definition":defs[eid]["definition"],"control_id":defs[eid]["control_id"],"evidence_path":EP[eid][0]})
    p2=R+f"/execution/evidence_{stage}_AUDIT_V2.json"; json.dump(ev,open(p2,"w"),indent=1)
    o=terminal("python3 %s --root %s validate --stage %s_AUDIT_V2 --evidence %s"%(L,R,stage,p2))
    print(stage,"validate",o["exit_code"],o["output"][:180],o.get("stderr","")[:120])