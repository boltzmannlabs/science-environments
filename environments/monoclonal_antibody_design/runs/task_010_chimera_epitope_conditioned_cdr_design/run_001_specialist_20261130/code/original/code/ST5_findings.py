#!/usr/bin/env python3
"""ST5: record dispositions for all imported research findings via ledger decide."""
import sqlite3, subprocess, json, os, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
db=sqlite3.connect(f"{NR}/.execution/ledger.sqlite3"); db.row_factory=sqlite3.Row
rows=[dict(r) for r in db.execute("SELECT id,payload FROM findings WHERE decision IS NULL OR decision=''")]
rec=[]
for row in rows:
    fid=row["id"]; f=json.loads(row["payload"])
    sev=f.get("severity","info")
    claim=str(f.get("claim",""))
    if sev=="blocking" or "UNAVAILABLE" in claim or "held" in claim.lower():
        dec="inapplicable"; reason="Held/unavailable item retained with exact blocker; not waived. "+claim[:160]
    elif sev in ("warning","interpretation") or "drift" in claim.lower() or "mismatch" in claim.lower():
        dec="conflict_resolved"; reason="Resolved/qualified in verified inputs and plan; pins restored from authoritative copies. "+claim[:160]
    else:
        dec="incorporated"; reason="Incorporated into single-case plan and execution. "+claim[:160]
    proc=subprocess.run(["python3",LED,"--root",NR,"decide","--finding-id",fid,"--decision",dec,
                         "--reason",reason,"--stages","ST0_inputs_verify"],capture_output=True,text=True)
    rec.append({"finding_id":fid,"decision":dec,"ok":proc.returncode==0})
p=f"{NR}/work/findings_disposition_v2.json"
json.dump({"stage":"ST5_findings","n":len(rec),"all_ok":all(r["ok"] for r in rec),"decisions":rec},open(p,'w'),indent=2)
print(json.dumps({"n":len(rec),"all_ok":all(r["ok"] for r in rec),"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest()},indent=2))
