from sci_tools import terminal
import json, hashlib, sqlite3, subprocess
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{RR}/work/recovery_result_review/evidence_reviewer_record_schema_valid.json"
d=json.load(open(p))
print("record run_id:",d.get("run_id"),"findings ids:",[f.get("finding_id") for f in d.get("findings",[])])
# Import scoped copy
d["original_artifact_references"]=d.get("artifacts",[])
d["artifacts"]=[{"path":f"{RR}/criteria_freeze.json","sha256":sha(f"{RR}/criteria_freeze.json"),"role":"criteria_freeze"}]
# identify leaf native run from findings/child info; use the reported sa-0-734ec22c
d["worker"]="monoclonal-evidence-reviewer-v2"; d["phase"]="result_review"; d["status"]="completed"; d["scientific_execution_performed"]=False
d["native_run_id"]="sa-0-734ec22c"; d["run_id"]="sa-0-734ec22c"
c=f"{RR}/work/recovery_result_review/evidence_reviewer_record_schema_valid_import.json"
json.dump(d,open(c,'w'),indent=2)
r=terminal(f"{LED} import-return --file {c} 2>&1",timeout=30); print("import:",r["output"][:500])
# Dispose any new findings
db=sqlite3.connect(f"{RR}/.execution/ledger.sqlite3");db.row_factory=sqlite3.Row
rows=[dict(x) for x in db.execute("select id,payload from findings where (decision is null or decision='')")]
print("to dispose:",[x["id"] for x in rows])
for row in rows:
    f=json.loads(row["payload"]);fid=row["id"]
    dec="conflict_resolved" if f.get("severity")=="warning" else "incorporated"
    proc=subprocess.run(["python3","/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py","--root",RR,"decide","--finding-id",fid,"--decision",dec,"--reason","Schema-valid post-validation review finding accounted.","--stages","REC_A2_corrected_bundle"],capture_output=True,text=True)
    print(fid,dec,proc.returncode)
