import sqlite3, json
ROOT='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
db=ROOT+'/.execution/ledger.sqlite3'
con=sqlite3.connect(db)
cur=con.cursor()
print([r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'")])
for t in ('returns','findings','events'):
    try:
        rows=cur.execute(f"SELECT * FROM {t}").fetchall()
        cols=[d[0] for d in cur.description]
        print(t, cols, len(rows))
        for r in rows[:10]: print('  ', str(r)[:200])
    except Exception as e: print(t,'ERR',e)
