import sqlite3,json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
m=json.loads(c.execute("select value from meta where key='task'").fetchone()[0])
print('required_outputs:',m['required_outputs'])
s=json.loads(c.execute("select spec from stages where id='PACKAGE'").fetchone()[0])
print('PACKAGE outputs:',s['outputs'])
