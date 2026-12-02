import sqlite3,json
c=sqlite3.connect('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3')
print(max(float(r[0]) for r in c.execute("select updated from stages where state='completed'")))
