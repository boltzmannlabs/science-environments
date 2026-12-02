import sqlite3,json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p)
for r in c.execute("select id,state,evidence from stages where id like 'PACKAGE%' order by id"):
    s=json.loads(r[2]) if r[2] else {}
    print(r[0],r[1],[a['path'].split('/')[-2:] for a in s.get('artifacts',[])][:6])
