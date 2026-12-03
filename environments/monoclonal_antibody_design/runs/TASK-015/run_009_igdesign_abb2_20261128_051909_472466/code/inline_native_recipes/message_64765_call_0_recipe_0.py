import sqlite3, json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/.execution/ledger.sqlite3'
c=sqlite3.connect(p); c.row_factory=sqlite3.Row
for t in ['meta','stages','returns','findings','jobs','events']:
    rows=[dict(r) for r in c.execute(f'select * from {t}')]
    print(f'--- {t}: {len(rows)} rows ---')
    for r in rows[:12]:
        print(json.dumps(r, default=str)[:500])
