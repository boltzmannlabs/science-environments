import sqlite3, subprocess

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# How was the vehicle launched? Check process/command history — look at task12 MAIN messages before vehicle creation for a terminal command
rows = con.execute("""SELECT rowid, role, tool_name, substr(COALESCE(content,''),1,250) FROM messages 
WHERE session_id='20261124_111957_ed3122' AND rowid BETWEEN 47400 AND 47460 ORDER BY rowid""").fetchall()
for r in rows:
    print(r)
con.close()
