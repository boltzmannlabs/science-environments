import sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
print('live stages:',con.execute("select count(*) from stages where state in ('launching','running','waiting_remote','validating')").fetchone()[0])
print('jobs:',con.execute("select count(*) from jobs").fetchone()[0])
