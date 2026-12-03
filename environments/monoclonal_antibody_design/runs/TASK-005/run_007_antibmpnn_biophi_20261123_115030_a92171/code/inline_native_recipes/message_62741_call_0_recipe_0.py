import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
# Search specifically in Task006 session for the successful oasis run command
rows=db.execute("SELECT session_id,id,tool_calls FROM messages WHERE tool_calls LIKE '%oasis-db%' LIMIT 30").fetchall()
print("rows with oasis-db:",len(rows))
for r in rows:
    try:
        calls=json.loads(r['tool_calls'] or '[]')
        for c in calls:
            f=c.get('function',{}); s=str(f.get('arguments',''))
            if 'oasis-db' in s:
                print("SESSION",r['session_id'],"MSG",r['id']); print(s[:1600]); print("---")
    except Exception: pass
db.close()