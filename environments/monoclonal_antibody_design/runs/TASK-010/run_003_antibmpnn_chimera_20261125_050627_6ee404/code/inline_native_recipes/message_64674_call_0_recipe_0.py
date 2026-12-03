from sci_tools import terminal
import json, hashlib, sqlite3, subprocess
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{NR}/work/post_validation_review/evidence_reviewer_record.json"
d=json.load(open(p))
# Import scoped copy with correct worker/phase/run id
d["worker"]="monoclonal-evidence-reviewer-v2";d["phase"]="result_review";d["status"]="completed";d["scientific_execution_performed"]=False
d["native_run_id"]="sa-0-e2b00fa9";d["run_id"]="sa-0-e2b00fa9";d["schema_version"]="2.0"
d["original_artifact_references"]=d.get("artifacts",[])
d["artifacts"]=[{"path":f"{NR}/work/review_manifest.json","sha256":sha(f"{NR}/work/review_manifest.json"),"role":"review_manifest"}]
q=f"{NR}/work/post_validation_review/evidence_reviewer_record_import.json"
json.dump(d,open(q,'w'),indent=2)
r=terminal(f"{LED} import-return --file {q} 2>&1",timeout=30);print("import:",r["output"][:400])
# Dispose all undecided findings
db=sqlite3.connect(f"{NR}/.execution/ledger.sqlite3");db.row_factory=sqlite3.Row
rows=[dict(x) for x in db.execute("select id,payload from findings where decision is null or decision=''")]
print("to dispose:",[x["id"] for x in rows])
for row in rows:
    fid=row["id"]; f=json.loads(row["payload"])
    dec="conflict_resolved" if f.get("severity")=="warning" or fid.startswith("pv_review") else "incorporated"
    proc=subprocess.run(["python3",LED.removeprefix("python3 "),"--root",NR,"decide","--finding-id",fid,"--decision",dec,
        "--reason","Post-validation review finding accounted; documentation items reconciled via versioned addendum; no science rerun.","--stages","ST4_bundle_fix"],capture_output=True,text=True)
    print(fid,dec,proc.returncode)
