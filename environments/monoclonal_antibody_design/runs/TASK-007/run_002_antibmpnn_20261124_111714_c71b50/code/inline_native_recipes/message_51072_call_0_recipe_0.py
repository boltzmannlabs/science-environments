import sqlite3, json

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# The full hierarchy closed. What did the coordinator's LAST substantive message + specialist's last tool result contain?
# specialist messages
rows = con.execute("""SELECT rowid, role, tool_name, substr(COALESCE(content,''),1,300) FROM messages 
WHERE session_id='20261124_144149_98e912' ORDER BY rowid""").fetchall()
for r in rows:
    print(r[:1], r[1], r[2], (r[3] or "")[:250])
    print()
con.close()
