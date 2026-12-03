from sci_tools import terminal
import sqlite3, json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
DB=f"{ROOT}/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
print("JOBS table:", list(con.execute("SELECT job_id,stage,state FROM jobs")) or "EMPTY (no remote/accepted jobs)")
con.close()
# No local stage processes should be running; check for any compute_properties/generation processes
r=terminal("ps -eo pid,cmd | grep -E 'compute_properties|run_generation|protein_mpnn_run|Running_AntiBMPNN' | grep -v grep || echo 'NO active scientific processes'")
print("Active processes:", r["output"].strip())
