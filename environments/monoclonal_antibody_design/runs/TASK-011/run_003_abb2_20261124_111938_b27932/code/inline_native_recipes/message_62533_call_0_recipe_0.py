import json, sqlite3, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
print('=== recovery ledger state')
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
tabs=[r[0] for r in con.execute("select name from sqlite_master where type='table'")]
print('tables:',tabs)
for t in ('meta','stages','returns'):
    if t in tabs:
        n=con.execute(f'select count(*) from {t}').fetchone()[0]
        print(f' {t}: {n} rows')
if 'meta' in tabs:
    for r in con.execute('select key,substr(value,1,80) from meta'): print('  meta',r)
