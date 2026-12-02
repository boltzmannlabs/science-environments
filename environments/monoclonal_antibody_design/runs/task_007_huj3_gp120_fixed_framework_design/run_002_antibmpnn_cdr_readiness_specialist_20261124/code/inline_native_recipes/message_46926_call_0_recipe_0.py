import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")

# How does capture() get triggered — check where capture is called and whether session 'message_count' path wiped it.
r = con.execute("SELECT message_count, created_source, source FROM sessions WHERE id='20261124_111714_c71b50'").fetchone()
print("msg_count:", r[0], "| created_source:", r[1], "| source:", r[2])

# Look at messages around session start for saved_specialists persistence
rows = con.execute("""SELECT rowid, role, substr(content,1,80), tool_name FROM messages 
WHERE session_id='20261124_111714_c71b50' ORDER BY rowid LIMIT 8""").fetchall()
for x in rows:
    print(x)
con.close()

# Where is capture called?
import subprocess
r2 = subprocess.run("grep -rn 'specialist_runtime.capture\\|capture(agent' /home/boltzmann10/Agent-Scientist/agent/*.py /home/boltzmann10/Agent-Scientist/sci_cli/*.py 2>/dev/null | head", shell=True, capture_output=True, text=True)
print(r2.stdout)
