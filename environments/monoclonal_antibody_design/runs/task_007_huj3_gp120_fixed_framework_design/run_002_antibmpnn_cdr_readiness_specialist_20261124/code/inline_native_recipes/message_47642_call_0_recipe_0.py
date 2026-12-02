import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# task12 vehicle subagent progress
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,150), tool_name FROM messages 
WHERE session_id='20261124_143221_61a501' ORDER BY rowid DESC LIMIT 10""").fetchall()
for r in reversed(rows):
    print(r)
con.close()
print()
print(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/research/DISPATCH_INSTRUCTION_v2.md").read()[:3000])
