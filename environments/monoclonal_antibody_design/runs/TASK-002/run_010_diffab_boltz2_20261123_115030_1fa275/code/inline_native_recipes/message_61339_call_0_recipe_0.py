import sqlite3,json
from pathlib import Path
root=Path('execution/execution_closure_v2')
db=sqlite3.connect(root/'.execution/ledger.sqlite3')
r=db.execute("SELECT attempt FROM stages WHERE id='S01R3-wf1-diffab-local'").fetchone()
print('attempt:',r[0])
d=root/'.execution/attempts'/r[0]
print('folder exists:',d.exists(),'files:',list(d.iterdir()) if d.exists() else [])
