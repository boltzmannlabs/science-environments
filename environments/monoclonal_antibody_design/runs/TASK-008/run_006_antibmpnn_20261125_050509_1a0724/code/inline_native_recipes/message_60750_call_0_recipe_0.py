import sqlite3, json
from pathlib import Path
ldb=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/.execution/ledger.sqlite3')
c=sqlite3.connect(ldb)
print('meta schema:', c.execute("PRAGMA table_info(meta)").fetchall())
print('events schema:', c.execute("PRAGMA table_info(events)").fetchall())
