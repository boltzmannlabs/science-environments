import sqlite3, json

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# full failure content of the final delegate_task result in the specialist session
row = con.execute("""SELECT content FROM messages 
WHERE session_id='20261124_144149_98e912' AND role='tool' AND rowid=50946""").fetchone()
d = json.loads(row[0])
print(json.dumps(d, indent=1)[:3000])
con.close()
