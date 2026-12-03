import json
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
d=json.loads((REC/'native_returns/evidence_review_result_review.json').read_text())
print("leaf record phase:",d.get('phase'),"worker:",d.get('worker'))
# Also earlier imported return? no. Need a research-phase reviewer return for worker coverage.
# Use the review package's coordinator to obtain a research-phase reviewer return? Simplest: import a research-phase return from the same leaf via a genuine native record if one exists.
import sqlite3
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
sid=json.loads((home/'subagent-runs/sa-0-80ce0e15.json').read_text())['session_id']
print("reviewer session",sid)
for (mid,content) in db.execute("SELECT id,content FROM messages WHERE session_id=? AND role='assistant' AND (tool_calls IS NULL OR tool_calls='[]') ORDER BY id DESC LIMIT 20",(sid,)):
    try: r=json.loads(content or '')
    except Exception: continue
    print(" msg",mid,"phase",r.get('phase'),"worker",r.get('worker'))
db.close()