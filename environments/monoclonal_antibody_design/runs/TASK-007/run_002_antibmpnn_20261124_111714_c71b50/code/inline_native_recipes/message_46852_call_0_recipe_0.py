import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
row = con.execute("SELECT id, model_config FROM sessions WHERE id='20261124_140250_817233'").fetchone()
sid, mc = row
d = json.loads(mc)
ss = d.get("saved_specialists", {})
print("count:", len(ss))
# print specialist names + enabled/revision
for n in sorted(ss):
    s = ss[n]
    print(n, "| enabled:", s.get("enabled"), "| needs_review:", s.get("needs_review"), "| rev:", s.get("revision"), "| children:", s.get("children"))
con.close()
