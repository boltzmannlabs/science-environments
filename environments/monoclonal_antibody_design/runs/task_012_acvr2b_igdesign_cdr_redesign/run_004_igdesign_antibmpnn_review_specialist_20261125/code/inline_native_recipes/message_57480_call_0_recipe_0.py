import subprocess, json, sqlite3, os, hashlib
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
DB=ROOT+"/.execution/ledger.sqlite3"
con=sqlite3.connect(DB); con.row_factory=sqlite3.Row
print("tables:",[r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")])
print("jobs:",[dict(r) for r in con.execute("SELECT * FROM jobs")])
print("event kinds (last 12):",[r[0] for r in con.execute("SELECT kind FROM events ORDER BY rowid DESC LIMIT 12")])
# verify all declared stage outputs still exist with matching hashes
bad=[]
for r in con.execute("SELECT id,spec,evidence,state FROM stages WHERE superseded_by IS NULL AND state='completed'"):
    spec=json.loads(r["spec"])
    for a in spec.get("outputs",[]):
        p=ROOT+"/"+a["path"] if not os.path.isabs(a["path"]) else a["path"]
        if not os.path.exists(p): bad.append((r["id"],a["path"],"MISSING"))
print("active-stage declared outputs missing:",bad)
# hash manifest
man=json.load(open(ROOT+"/acvr2b_results/RESULT_MANIFEST_review.json"))
badman=[k for k,v in man.items() if not os.path.exists(ROOT+"/"+k) or hashlib.sha256(open(ROOT+"/"+k,'rb').read()).hexdigest()!=v["sha256"]]
print("manifest mismatches:",badman)
print("STATE.md exists:",os.path.exists(ROOT+"/STATE.md"))
print("addendum exists:",os.path.exists(ROOT+"/acvr2b_results/REVIEW_ADDENDUM_v1.md"))
