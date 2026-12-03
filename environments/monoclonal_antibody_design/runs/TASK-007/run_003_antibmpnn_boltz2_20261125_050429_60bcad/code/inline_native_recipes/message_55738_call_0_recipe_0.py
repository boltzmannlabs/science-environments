from sci_tools import terminal
import sqlite3, json
DB="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
for fid in ["WS-006","WS-004","WS-005","WS-001","WS-008","ER-008"]:
    p=json.loads(con.execute("SELECT payload FROM findings WHERE id=?",(fid,)).fetchone()[0])
    print(f"=== {fid} ===")
    print(p.get('claim',''))
    print("  affected_stages:", p.get('affected_stages'))
    print()
con.close()
