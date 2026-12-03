import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,150), tool_name FROM messages 
WHERE session_id='20261124_144438_45a10c' ORDER BY rowid""").fetchall()
for r in rows:
    print(r)
con.close()
