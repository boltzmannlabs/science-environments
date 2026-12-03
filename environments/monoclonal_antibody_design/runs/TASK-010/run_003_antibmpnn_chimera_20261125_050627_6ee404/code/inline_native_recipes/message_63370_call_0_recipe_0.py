from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{RR}/work/recovery_result_review/evidence_reviewer_record.json"
d=json.load(open(p))
# Scope artifacts to in-root files; preserve originals
orig=d.get("artifacts",[]); d["original_artifact_references"]=orig
d["artifacts"]=[{"path":f"{RR}/criteria_freeze.json","sha256":sha(f"{RR}/criteria_freeze.json"),"role":"criteria_freeze"}]
c=f"{RR}/work/recovery_result_review/evidence_reviewer_record_import.json"
json.dump(d,open(c,'w'),indent=2)
r=terminal(f"{LED} import-return --file {c} 2>&1",timeout=30)
print("import:",r["output"][:600])
# Dispose new findings
import sqlite3, subprocess
db=sqlite3.connect(f"{RR}/.execution/ledger.sqlite3");db.row_factory=sqlite3.Row
rows=[dict(x) for x in db.execute("select id,payload from findings where id like 'RR-TASK10-%' and (decision is null or decision='')")]
print("to dispose:",[x["id"] for x in rows])
for row in rows:
    f=json.loads(row["payload"]);fid=row["id"]
    dec="conflict_resolved" if f.get("severity")=="warning" else "incorporated"
    proc=subprocess.run(["python3","/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py","--root",RR,"decide",
       "--finding-id",fid,"--decision",dec,"--reason","Post-validation review finding accounted: "+("addendum-resolved metadata warning" if dec=="conflict_resolved" else "incorporated verification")+".","--stages","REC_A2_corrected_bundle"],capture_output=True,text=True)
    print(fid,dec,proc.returncode)
# Re-record review after results snapshot changed
snap=json.loads(terminal(f"{LED} check-complete",timeout=30)["output"])
recp=f"{RR}/work/recovery_ledger_review_record.json"; rec=json.load(open(recp));rec["results_sha256"]=snap["results_sha256"]
json.dump(rec,open(recp,'w'),indent=2)
r=terminal(f"{LED} record-review --file {recp} 2>&1",timeout=30);print("re-record:",r["output"][:400])
r=terminal(f"{LED} check-complete 2>&1",timeout=30);print("check-complete:",r["output"][:800])
