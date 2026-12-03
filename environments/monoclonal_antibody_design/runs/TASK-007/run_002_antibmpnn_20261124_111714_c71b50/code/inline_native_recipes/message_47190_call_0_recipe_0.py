import subprocess
r = subprocess.run("grep -rn 'persist_snapshot_config\|_session_init_model_config' /home/boltzmann10/Agent-Scientist/agent/*.py /home/boltzmann10/Agent-Scientist/sci_cli/*.py 2>/dev/null | grep -v 'def persist_snapshot_config' | head -20", shell=True, capture_output=True, text=True)
print(r.stdout)

# Also check task6 sibling MAIN session state
import sqlite3, json
con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
row = con.execute("SELECT model_config FROM sessions WHERE id='20261124_111636_444612'").fetchone()
mc = json.loads(row[0]) if row and row[0] else {}
print("task6 MAIN session has saved_specialists:", "saved_specialists" in mc, "| keys:", list(mc.keys()))
con.close()
