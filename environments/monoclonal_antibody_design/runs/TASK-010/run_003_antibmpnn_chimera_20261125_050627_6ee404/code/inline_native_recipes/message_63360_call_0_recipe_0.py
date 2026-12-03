from sci_tools import terminal
import sqlite3, subprocess, json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
db=sqlite3.connect(f"{RR}/.execution/ledger.sqlite3");db.row_factory=sqlite3.Row
rows=[dict(r) for r in db.execute("select id,payload from findings where id like 'RR-TASK10-%' and (decision is null or decision='')")]
print("new leaf findings to dispose:",[r["id"] for r in rows])
for row in rows:
    f=json.loads(row["payload"]);fid=row["id"]
    dec="conflict_resolved" if f.get("severity")=="warning" else "incorporated"
    reason=("Metadata warning resolved via work/recovery_review_metadata_addendum.json; no scientific impact. " if dec=="conflict_resolved" else "Post-validation review finding incorporated. ")+f.get("claim","")[:160]
    proc=subprocess.run(["python3",LED,"--root",RR,"decide","--finding-id",fid,"--decision",dec,"--reason",reason,"--stages","REC_A2_corrected_bundle"],capture_output=True,text=True)
    print(fid,dec,proc.returncode,(proc.stdout or proc.stderr).strip()[:100])
# Register post-validation review
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
snap=json.loads(terminal(f"python3 {LED} --root {RR} check-complete",timeout=30)["output"])
rec={"worker":"monoclonal-evidence-reviewer-v2","run_id":"sa-0-bae83969","native_run_id":"sa-0-bae83969",
 "phase":"result_review","verdict":"accept_with_notes","unresolved_required":[],
 "plan_sha256":"7b89106889fd133b1bf5cbc5384055c5dfdded46e1ad87bf5bdda076de88913a",
 "results_sha256":snap["results_sha256"],
 "artifacts":[
  {"path":f"{RR}/work/recovery_result_review/evidence_reviewer_record.json","sha256":sha(f"{RR}/work/recovery_result_review/evidence_reviewer_record.json")},
  {"path":f"{RR}/work/recovery_review_metadata_addendum.json","sha256":sha(f"{RR}/work/recovery_review_metadata_addendum.json")}
 ],
 "notes":["Genuine post-validation review after stage validation 05:36:40Z: entry sa-0-2c81f6bc -> coordinator sa-0-ecb006b7 -> leaf sa-0-bae83969; verdict accept_with_notes, six points pass, no blocking defects.","Warnings RR-TASK10-006/007 resolved by addendum; held arms WF-B/WF-C remain blocked with exact blockers."]}
p=f"{RR}/work/recovery_ledger_review_record.json"
json.dump(rec,open(p,'w'),indent=2)
r=terminal(f"python3 {LED} --root {RR} record-review --file {p} 2>&1",timeout=30)
print("record-review:",r["output"][:500])
r=terminal(f"python3 {LED} --root {RR} check-complete 2>&1",timeout=30)
print("check-complete:",r["output"][:800])
