import sqlite3
from pathlib import Path
# Inspect the existing ledger DB thoroughly
p=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/.execution/ledger.sqlite3')
c=sqlite3.connect(p)
for t in ['meta','stages','returns','findings','jobs','events']:
    rows=c.execute(f'SELECT * FROM {t}').fetchall()
    print(f"=== {t}: {len(rows)} rows ===")
    for r in rows[:5]: print('  ',str(r)[:300])
