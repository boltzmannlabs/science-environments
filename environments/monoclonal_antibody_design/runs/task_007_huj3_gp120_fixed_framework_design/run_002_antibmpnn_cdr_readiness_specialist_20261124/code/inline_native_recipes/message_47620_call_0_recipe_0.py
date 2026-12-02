import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# find the vehicle session for task12 (message content mentions 'vehicle session (v2)')
rows = con.execute("""SELECT session_id, rowid, substr(content,1,200) FROM messages 
WHERE content LIKE '%vehicle session (v2)%' ORDER BY rowid DESC LIMIT 5""").fetchall()
for r in rows:
    print(r)
con.close()
