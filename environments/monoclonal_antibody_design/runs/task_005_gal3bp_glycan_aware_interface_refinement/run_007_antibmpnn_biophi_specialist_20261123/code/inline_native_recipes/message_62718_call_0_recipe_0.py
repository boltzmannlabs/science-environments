import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
for rid,w in [('sa-0-3fd8e7f6','antigen-researcher-v2'),('sa-1-37705cfe','monoclonal-benchmark-analyst')]:
    r=json.loads((home/'subagent-runs'/f'{rid}.json').read_text())
    sid=r['session_id']; print("="*60,"\n",rid,sid)
    rows=list(db.execute("SELECT id,role,length(content) lc,substr(content,1,90) s FROM messages WHERE session_id=? ORDER BY id DESC LIMIT 8",(sid,)))
    for m in rows: print(" ",m['id'],m['role'],m['lc'],repr(m['s']))
db.close()