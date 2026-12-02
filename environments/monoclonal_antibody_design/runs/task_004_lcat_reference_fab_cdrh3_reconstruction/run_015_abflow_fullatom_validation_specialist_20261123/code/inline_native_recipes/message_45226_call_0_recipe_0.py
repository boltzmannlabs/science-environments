import subprocess, json, sqlite3
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
con=sqlite3.connect(NEW+'/.execution/ledger.sqlite3')
ids=[r[0] for r in con.execute("SELECT id FROM findings ORDER BY id")]
print(len(ids))
for i in ids: print(i)
