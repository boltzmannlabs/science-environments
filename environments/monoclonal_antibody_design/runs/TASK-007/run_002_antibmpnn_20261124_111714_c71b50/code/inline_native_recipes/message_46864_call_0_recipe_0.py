import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# Inspect current profile specialist store (on-disk truth) vs this session
row = con.execute("SELECT id, model_config FROM sessions WHERE id='20261124_111714_c71b50'").fetchone()
print("current session mc keys:", list(json.loads(row[1]).keys()))
print("message_count:", con.execute("SELECT message_count FROM sessions WHERE id='20261124_111714_c71b50'").fetchone())
con.close()

# on-disk specialist inventory
import subprocess
r = subprocess.run("grep -rn 'def inventory' /home/boltzmann10/Agent-Scientist/agent/specialist_store.py | head -3", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("sed -n '1,60p' /home/boltzmann10/Agent-Scientist/agent/specialist_store.py", shell=True, capture_output=True, text=True)
print(r2.stdout[:2500])
