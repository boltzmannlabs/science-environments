import sqlite3

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# Full first user message of the vehicle session for task12 (the launch instruction pattern)
row = con.execute("""SELECT content FROM messages WHERE session_id='20261124_143135_dc7ad9' AND role='user' ORDER BY rowid LIMIT 1""").fetchone()
print(row[0])
con.close()
