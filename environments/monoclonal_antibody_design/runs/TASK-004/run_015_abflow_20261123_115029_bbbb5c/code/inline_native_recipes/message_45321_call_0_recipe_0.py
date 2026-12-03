import sqlite3, json
con=sqlite3.connect('.execution/ledger.sqlite3')
con.row_factory=sqlite3.Row
for r in con.execute('SELECT id,state,attempt,job_id,superseded_by FROM stages'):
    print(dict(r))
