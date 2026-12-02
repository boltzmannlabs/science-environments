import sqlite3,json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
for r in c.execute("select id,state,attempt,evidence is not null from stages where id='PACKAGE'"): print(r)
print('validate code:')
