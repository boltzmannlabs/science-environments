import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# coordinator's current state — is it wrapping up?
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,200), tool_name FROM messages 
WHERE session_id='20261124_144438_45a10c' ORDER BY rowid DESC LIMIT 4""").fetchall()
for r in reversed(rows):
    print(r)
con.close()
