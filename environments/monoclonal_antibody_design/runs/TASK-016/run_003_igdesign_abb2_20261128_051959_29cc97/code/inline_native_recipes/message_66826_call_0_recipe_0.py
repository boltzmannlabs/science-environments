import sqlite3
c=sqlite3.connect('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3')
for (f,) in c.execute('select id from findings where decision is null order by id'): print(f)
