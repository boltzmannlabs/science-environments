import json
d = json.load(open("/home/boltzmann10/.sci/subagents/antibody-specialist-v2.json"))
print("name:", d["name"], "| enabled:", d["enabled"], "| needs_review:", d["needs_review"], "| revision:", d["revision"], "| automatic:", d["automatic"])

# Compare with the revision captured in the healthy sibling session
import sqlite3
con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
mc = json.loads(con.execute("SELECT model_config FROM sessions WHERE id='20261124_140250_817233'").fetchone()[0])
snap = mc["saved_specialists"]["antibody-specialist-v2"]
print("snapshot rev (healthy session):", snap["revision"])
print("match:", snap["revision"] == d["revision"])
con.close()

# count all specialist files
import glob
print("specialist files:", len(glob.glob("/home/boltzmann10/.sci/subagents/*.json")))
