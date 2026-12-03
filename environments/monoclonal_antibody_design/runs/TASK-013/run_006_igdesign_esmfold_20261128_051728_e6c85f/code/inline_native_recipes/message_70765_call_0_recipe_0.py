import sqlite3,json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
for row in c.execute('select run_id,worker,phase,payload,sha256 from returns'):
    d=json.loads(row[3]); print(row[0],"| worker",row[1],"| phase",row[2],"| native_in_payload",d.get('native_run_id'),"| findings",len(d.get('findings',[])))
print("=== findings table sample ===")
print([r[1] for r in c.execute('pragma table_info(findings)')])
for r in c.execute("select id,run_id from findings where id='antigen.004'"): print(r)
