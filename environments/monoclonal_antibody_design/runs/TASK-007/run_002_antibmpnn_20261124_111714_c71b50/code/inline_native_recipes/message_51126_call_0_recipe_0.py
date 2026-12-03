import sqlite3, json

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# coordinator's final substantive messages — the consolidation was interrupted at 429; find the last real content
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,500) FROM messages 
WHERE session_id='20261124_144438_45a10c' AND role='assistant' ORDER BY rowid DESC LIMIT 3""").fetchall()
for r in rows:
    print(r[0], (r[2] or "")[:400])
    print()
con.close()
