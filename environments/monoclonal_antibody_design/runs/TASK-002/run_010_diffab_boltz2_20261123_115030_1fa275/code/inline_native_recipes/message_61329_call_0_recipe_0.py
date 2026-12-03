import sqlite3
v=sqlite3.connect('execution/execution_closure_v2/.execution/ledger.sqlite3').execute("SELECT spec FROM stages WHERE id='S01R3-wf1-diffab-local'").fetchone()[0]
print('type:',type(v).__name__)
