import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,140), tool_name FROM messages 
WHERE session_id='20261124_152501_614e9b' ORDER BY rowid DESC LIMIT 3""").fetchall()
for r in reversed(rows):
    print(r)
con.close()
