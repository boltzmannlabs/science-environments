import json, sqlite3
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
con=sqlite3.connect(REC+'/.execution/ledger.sqlite3')
for r in con.execute('select id,state,superseded_by from stages order by id'): print(r)
