import sqlite3,json
c=sqlite3.connect('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3')
s=json.loads(c.execute("select spec from stages where id='W2_100'").fetchone()[0]); print(s['command'], s['state'])
