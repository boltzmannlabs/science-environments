import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
row = con.execute("""SELECT content FROM messages 
WHERE session_id='20261124_144438_45a10c' AND rowid=50930""").fetchone()
print(row[0][:1500])
con.close()
