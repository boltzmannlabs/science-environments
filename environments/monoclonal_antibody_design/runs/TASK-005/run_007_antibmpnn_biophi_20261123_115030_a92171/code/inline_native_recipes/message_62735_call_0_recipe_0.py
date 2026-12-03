import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
# Find Task006 bioPhi oasis actual native commands in state.db (tool_calls)
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
rows=db.execute("SELECT session_id,id,tool_calls FROM messages WHERE tool_calls LIKE '%oasis%' OR tool_calls LIKE '%biophi%' LIMIT 20").fetchall()
print("found oasis tool_calls rows:",len(rows))
for r in rows[:8]:
    print("session",r['session_id'],"msg",r['id'])
    try:
        calls=json.loads(r['tool_calls'] or '[]')
        for c in calls:
            f=c.get('function',{}); a=f.get('arguments','')
            s=str(a)
            if 'oasis' in s or 'biophi' in s: print("  ",f.get('name'),s[:700])
    except Exception as e: print("  parse err",e)
db.close()