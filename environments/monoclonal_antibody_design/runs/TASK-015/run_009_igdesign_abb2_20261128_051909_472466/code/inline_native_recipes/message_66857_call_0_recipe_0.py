import sqlite3
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
print([r[1] for r in c.execute('pragma table_info(findings)')])
print([dict(zip([x[1] for x in c.execute('pragma table_info(findings)')],r)) for r in c.execute('select * from findings limit 2')])
