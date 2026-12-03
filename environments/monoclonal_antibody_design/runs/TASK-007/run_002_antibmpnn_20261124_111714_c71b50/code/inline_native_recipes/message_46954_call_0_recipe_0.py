import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# session_model_config-like storage: check state_meta or session_model_usage
rows = con.execute("SELECT * FROM state_meta LIMIT 5").fetchall()
cols = [c[1] for c in con.execute("PRAGMA table_info(state_meta)")]
print("state_meta cols:", cols, rows[:2])

# check get_session_model_config_value implementation target table
import subprocess
r = subprocess.run("grep -rn -A10 'def get_session_model_config_value\\|def set_session_model_config' /home/boltzmann10/Agent-Scientist --include='*.py' | head -40", shell=True, capture_output=True, text=True)
print(r.stdout)
con.close()
