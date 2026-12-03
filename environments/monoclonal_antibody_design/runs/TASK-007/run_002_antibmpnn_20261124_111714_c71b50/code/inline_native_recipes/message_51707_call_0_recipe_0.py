import sqlite3, os, json

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,300) FROM messages 
WHERE session_id='20261124_144106_4b9a2f' ORDER BY rowid DESC LIMIT 3""").fetchall()
for r in reversed(rows):
    print(r)
con.close()

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research"
p = rdir + "/returns/research_return.json"
print("\nreturn file:", os.path.isfile(p))
if os.path.isfile(p):
    d = json.load(open(p))
    print("keys:", sorted(d.keys()))
    print(json.dumps(d.get("validation", {}), indent=1))
