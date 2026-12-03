from sci_tools import terminal
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(65536),b''): h.update(c)
    return h.hexdigest()
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,json
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3')
row=db.execute(\"select value from kv where key='results_sha256'\").fetchone()
print('ledger results_sha256:', row[0] if row else None)
PY
""", timeout=30)
print(r["output"])
print("review record sha:", sha(f"{ROOT}/work/result_review/evidence_reviewer_record.json"))
