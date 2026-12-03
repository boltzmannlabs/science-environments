from sci_tools import terminal
import sqlite3
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
DB=f"{ROOT}/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
cols=[r[1] for r in con.execute("PRAGMA table_info(jobs)")]
print("jobs columns:",cols)
rows=list(con.execute("SELECT * FROM jobs"))
print("jobs rows:",rows if rows else "EMPTY (no remote/accepted jobs to reconcile)")
con.close()
r=terminal("ps -eo pid,cmd | grep -E 'compute_properties|run_generation|protein_mpnn_run|Running_AntiBMPNN' | grep -v grep || echo 'NO active scientific processes'")
print("Active processes:", r["output"].strip())
