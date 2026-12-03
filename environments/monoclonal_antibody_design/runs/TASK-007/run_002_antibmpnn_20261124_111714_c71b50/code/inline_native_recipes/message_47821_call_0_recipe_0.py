import sqlite3, time, json

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# the subagent child = antibody-specialist-v2 run; check its messages
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,160), tool_name FROM messages 
WHERE session_id='20261124_144149_98e912' ORDER BY rowid""").fetchall()
for r in rows:
    print(r)
con.close()
