import json, sqlite3
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
rows=[r[0] for r in con.execute("SELECT id FROM findings ORDER BY id")]
for r in rows: print(r)
