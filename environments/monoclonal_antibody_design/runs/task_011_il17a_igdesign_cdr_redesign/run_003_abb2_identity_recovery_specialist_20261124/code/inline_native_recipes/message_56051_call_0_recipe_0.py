import sqlite3
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
con=sqlite3.connect(R+'/.execution/ledger.sqlite3'); con.row_factory=sqlite3.Row
for r in con.execute('select run_id,worker,phase from returns order by run_id'): print(dict(r))
