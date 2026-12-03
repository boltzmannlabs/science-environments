from sci_tools import terminal
import sqlite3
DB="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
print("TABLES:", [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")])
print("META:")
for k,v in con.execute("SELECT key,value FROM meta"):
    print(" ",k,"=",v[:300] if isinstance(v,str) else v)
print("STAGES:", list(con.execute("SELECT id,state FROM stages")))
print("RETURNS:", list(con.execute("SELECT run_id,worker,phase FROM returns")))
print("FINDINGS count:", con.execute("SELECT count(*) FROM findings").fetchone()[0])
con.close()
