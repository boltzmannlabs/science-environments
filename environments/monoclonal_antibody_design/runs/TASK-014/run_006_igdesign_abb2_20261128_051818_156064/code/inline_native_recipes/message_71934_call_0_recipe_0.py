from sci_tools import terminal
import json,hashlib,os,shutil
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
AAR=json.load(open(R+"/results/aar_metrics.json"))
correct={"A3_1":AAR["hcdr3_1shot"]["one_shot"]["overall_aar"],"A3_100":AAR["hcdr3_best100"]["best_of_n"]["overall_aar"],
         "A123_1":AAR["hcdr123_1shot"]["one_shot"]["overall_aar"],"A123_100":AAR["hcdr123_best100"]["best_of_n"]["overall_aar"]}
# read current stage specs via sqlite for all affected stages
import sqlite3
db=sqlite3.connect(R+"/.execution/ledger.sqlite3")
def spec(sid):
    r=db.execute("SELECT spec FROM stages WHERE id=?",(sid,)).fetchone(); return json.loads(r[0]) if r else None
for sid in ["A3_1","A123_1","A123_100"]:
    s=spec(sid)
    new=dict(s); new["kind"]="manual"; new["version"]=(s["version"]+"-scope-corrected"); new.pop("command",None);new.pop("cwd",None);new.pop("resources",None)
    # versioned audit outputs
    new["outputs"]=[{"path":o["path"].replace("_samples.csv","_scope_audit.csv")} for o in s["outputs"]]
    os.makedirs(R+"/results/raw/scope_audit",exist_ok=True)
    for o in s["outputs"]:
        src=o["path"].split("/")[-1]; dst=o["path"].replace("_samples.csv","_scope_audit.csv")
        shutil.copy2(R+"/"+o["path"],R+"/"+dst)
    p=R+f"/execution/{sid}_scope_corrected.json";json.dump(new,open(p,"w"),indent=1)
    o=terminal("python3 %s --root %s replace-stage --stage %s --file %s --reason 'Evidence-only scope correction from source AAR pools; no generation rerun. Versioned audit outputs preserve originals.'"%(L,R,sid,p))
    print(sid,"replace rc",o["exit_code"],o["output"][:200],o.get("stderr","")[:150])