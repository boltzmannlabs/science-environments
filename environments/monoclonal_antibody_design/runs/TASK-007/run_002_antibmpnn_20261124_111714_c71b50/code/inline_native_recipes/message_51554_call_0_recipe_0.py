import sqlite3, os, json

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,250) FROM messages 
WHERE session_id='20261124_144106_4b9a2f' ORDER BY rowid DESC LIMIT 3""").fetchall()
for r in reversed(rows):
    print(r)
con.close()

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research"
print("\nreturns:", os.path.isdir(rdir + "/returns") and sorted(os.listdir(rdir + "/returns")))
if os.path.isfile(rdir + "/returns/research_return.json"):
    d = json.load(open(rdir + "/returns/research_return.json"))
    print("keys:", sorted(d.keys()))
    print("five_workers_present:", d.get("validation", {}).get("five_workers_present"))
