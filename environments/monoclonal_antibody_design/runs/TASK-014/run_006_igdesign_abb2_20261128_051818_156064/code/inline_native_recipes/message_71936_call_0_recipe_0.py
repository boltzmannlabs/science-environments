from sci_tools import terminal
import json,hashlib,os,shutil,sqlite3,subprocess
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
AAR=json.load(open(R+"/results/aar_metrics.json"))
correct={"A3_1":("hcdr3_1shot","one_shot",AAR["hcdr3_1shot"]["one_shot"]["overall_aar"]),
         "A123_1":("hcdr123_1shot","one_shot",AAR["hcdr123_1shot"]["one_shot"]["overall_aar"]),
         "A123_100":("hcdr123_best100","best_of_n",AAR["hcdr123_best100"]["best_of_n"]["overall_aar"])}
db=sqlite3.connect(R+"/.execution/ledger.sqlite3")
def spec(sid): return json.loads(db.execute("SELECT spec FROM stages WHERE id=?",(sid,)).fetchone()[0])
plan=json.load(open(R+"/execution/frozen_plan.json"))
defs={e["id"]:e for e in plan["endpoints"]}
for sid,(pool,rule,val) in correct.items():
    s=spec(sid)
    new=json.loads(json.dumps(s)); new["id"]=sid+"_SCOPE_AUDIT"; new["kind"]="manual"; new["version"]="scope-corrected-manual-audit-v1"
    new.pop("command",None);new.pop("cwd",None);new.pop("resources",None)
    new["outputs"]=[{"path":o["path"].replace("_samples.csv","_scope_audit.csv")} for o in s["outputs"]]
    p=R+f"/execution/{sid}_scope_audit.json"; json.dump(new,open(p,"w"),indent=1)
    o=terminal("python3 %s --root %s replace-stage --stage %s --file %s --reason 'Evidence-only AAR scope correction: use stage-specific pool/rule from unchanged results/aar_metrics.json (%s/%s=%.7f); no generation rerun or fabricated receipt.'"%(L,R,sid,p,pool,rule,val))
    print(sid,"replace",o["exit_code"],o["output"][:160],o.get("stderr","")[:120])
    outs=[o["path"] for o in new["outputs"]]
    arts=[{"path":x,"sha256":sha(R+"/"+x)} for x in outs+["results/aar_metrics.json"]]
    ev={"outcome":"success","summary":f"Manual scope audit of already-executed {pool}; AAR from {rule} only","artifacts":arts,
        "endpoints":[{"id":"AAR","status":"computed","value":val,"definition":defs["AAR"]["definition"],"control_id":defs["AAR"]["control_id"],"evidence_path":"results/aar_metrics.json"}]}
    p2=R+f"/execution/evidence_{sid}_SCOPE_AUDIT.json"; json.dump(ev,open(p2,"w"),indent=1)
    o=terminal("python3 %s --root %s validate --stage %s_SCOPE_AUDIT --evidence %s"%(L,R,sid,p2))
    print(sid,"validate",o["exit_code"],o["output"][:180])