import sqlite3,json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
print([r[1] for r in c.execute('pragma table_info(returns)')])
for row in c.execute('select run_id,payload,findings from returns'):
    d=json.loads(row[1]); print(row[0],"| worker",d.get('worker'),"| native",d.get('native_run_id'),"| phase",d.get('phase'),"| findings stored:",len(json.loads(row[2])) if row[2] else 0)
