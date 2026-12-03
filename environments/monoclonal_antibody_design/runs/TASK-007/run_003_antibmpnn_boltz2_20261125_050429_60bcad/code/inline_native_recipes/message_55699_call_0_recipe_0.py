from sci_tools import terminal
import sqlite3, json
DB="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
rows=list(con.execute("SELECT id,decision,payload FROM findings ORDER BY id"))
for fid,dec,payload in rows:
    p=json.loads(payload)
    claim=p.get('claim','')[:160].replace('\n',' ')
    print(f"{fid:8} [{dec or 'None':12}] {claim}")
con.close()
