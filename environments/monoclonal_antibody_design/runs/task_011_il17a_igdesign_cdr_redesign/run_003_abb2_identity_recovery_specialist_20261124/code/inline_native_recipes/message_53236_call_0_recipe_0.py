import sqlite3, json
con=sqlite3.connect('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/.execution/ledger.sqlite3')
con.row_factory=sqlite3.Row
tabs=[r[0] for r in con.execute("select name from sqlite_master where type='table'")]
print("tables:", tabs)
for t in ('stages','returns','reviews','findings'):
    if t in tabs:
        rows=[dict(r) for r in con.execute(f"select * from {t}")]
        print(f"--- {t} ({len(rows)})")
        for r in rows:
            print({k:v for k,v in r.items() if v is not None and k not in ('payload','detail')})
