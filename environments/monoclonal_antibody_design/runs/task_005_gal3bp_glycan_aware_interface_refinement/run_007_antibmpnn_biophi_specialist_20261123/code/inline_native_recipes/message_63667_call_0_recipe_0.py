import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
# Find any research/preflight review record from the reviewer in this recovery chain sessions
for sid in ['20261126_055037_8d7ab7']:
    for (mid,content) in db.execute("SELECT id,content FROM messages WHERE session_id=? AND role='assistant'",(sid,)):
        try: r=json.loads(content or '')
        except Exception: continue
        if isinstance(r,dict) and r.get('worker')=='monoclonal-evidence-reviewer-v2':
            print("msg",mid,"phase",r.get('phase'))
db.close()