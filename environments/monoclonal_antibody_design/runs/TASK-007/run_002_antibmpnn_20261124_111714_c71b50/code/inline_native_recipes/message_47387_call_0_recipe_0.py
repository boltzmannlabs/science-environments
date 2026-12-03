import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# Check END reason / state of this session and whether it's a background chat worker
row = con.execute("SELECT ended_at, end_reason, last_activity_at FROM sessions WHERE id='20261124_111714_c71b50'").fetchone()
print("session end:", row)
# last few messages
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,150) FROM messages 
WHERE session_id='20261124_111714_c71b50' ORDER BY rowid DESC LIMIT 6""").fetchall()
for r in reversed(rows):
    print(r)
con.close()
