import subprocess, json, sqlite3

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# list all finding ids to decide on
con = sqlite3.connect(f"file:{task_dir}/.execution/ledger.sqlite3?mode=ro", uri=True)
rows = con.execute("SELECT id, run_id FROM findings").fetchall()
con.close()
print(len(rows), "findings")
ids = [r[0] for r in rows]
print(ids)
