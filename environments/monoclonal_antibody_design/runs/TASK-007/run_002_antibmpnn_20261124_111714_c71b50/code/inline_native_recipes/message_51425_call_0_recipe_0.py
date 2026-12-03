import sqlite3, os

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,200), tool_name FROM messages 
WHERE session_id='20261124_144106_4b9a2f' ORDER BY rowid DESC LIMIT 5""").fetchall()
for r in reversed(rows):
    print(r)
con.close()

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research"
print("\nreturns:", os.path.isdir(rdir + "/returns") and sorted(os.listdir(rdir + "/returns")))
