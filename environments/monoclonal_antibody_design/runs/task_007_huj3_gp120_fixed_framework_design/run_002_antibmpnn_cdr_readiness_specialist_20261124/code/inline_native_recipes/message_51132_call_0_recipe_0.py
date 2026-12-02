import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# how far did the coordinator get before the 429? list its last 12 messages
rows = con.execute("""SELECT rowid, role, tool_name, substr(COALESCE(content,''),1,200) FROM messages 
WHERE session_id='20261124_144438_45a10c' ORDER BY rowid DESC LIMIT 12""").fetchall()
for r in reversed(rows):
    print(r[0], r[1], r[2], (r[3] or "")[:160])
con.close()
