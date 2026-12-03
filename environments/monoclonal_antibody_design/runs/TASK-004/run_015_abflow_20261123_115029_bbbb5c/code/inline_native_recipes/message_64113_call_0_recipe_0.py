import sqlite3
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('findings cols:',[r[1] for r in con.execute('pragma table_info(findings)')])
for r in con.execute("select id, decision from findings where id like 'rvfresh.tr4.%'"): print(r)
