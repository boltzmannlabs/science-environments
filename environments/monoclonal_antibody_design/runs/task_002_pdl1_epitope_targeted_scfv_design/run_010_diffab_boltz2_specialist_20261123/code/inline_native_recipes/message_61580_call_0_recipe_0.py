import json, hashlib, sqlite3
from pathlib import Path
v2=Path('execution/execution_closure_v2')
canon=v2/'research/evidence_reviewer/final_result_review_record_v2.json'
d=json.loads(canon.read_text())
canon_hash=hashlib.sha256(canon.read_bytes()).hexdigest()
db=sqlite3.connect(v2/'.execution/ledger.sqlite3')
plan_sha=db.execute("SELECT value FROM meta WHERE key='plan_sha256'").fetchone()[0]
# results snapshot identity
import sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
rows=[dict(r) for r in (lambda c:[dict(zip([x[0] for x in c.description],r)) for r in c.fetchall()])(db.execute('SELECT id,fingerprint,state,superseded_by,evidence FROM stages ORDER BY id'))]
res_sha=L.identity(rows)
rec=dict(d)
rec['phase']='result_review'
rec['worker']='monoclonal-evidence-reviewer-v2'
rec['run_id']='run_004_diffab_codesign_local'
rec['native_run_id']='sa-0-bb8087bb'
rec['plan_sha256']=plan_sha
rec['results_sha256']=res_sha
rec['unresolved_required']=False
rec['artifacts']=[{'path':'research/evidence_reviewer/final_result_review_record_v2.json','sha256':canon_hash}]
rec['canonical_review_sha256']=canon_hash
rec['entry_native_run_id']='sa-0-84f66a76'
rec['coordinator_native_run_id']='sa-0-7fb9b6d2'
rec['finding_dispositions']={f['finding_id']:'accepted; see canonical review record' for f in d['findings']}
rec['source']='fresh hierarchy review sa-0-84f66a76 -> sa-0-7fb9b6d2 -> sa-0-bb8087bb (intermediate delivery)'
out=v2/'result_review_ledger_record.json'
out.write_text(json.dumps(rec,indent=2))
print('record written; plan_sha',plan_sha[:12],'results_sha',res_sha[:12],'canon_hash',canon_hash[:12])
