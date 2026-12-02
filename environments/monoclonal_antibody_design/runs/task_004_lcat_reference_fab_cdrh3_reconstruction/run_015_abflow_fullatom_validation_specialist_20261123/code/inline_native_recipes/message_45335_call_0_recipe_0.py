import sqlite3
con=sqlite3.connect('.execution/ledger.sqlite3')
con.row_factory=sqlite3.Row
r=con.execute("SELECT id,state FROM stages WHERE id='s2-agcdr-submit'").fetchone()
print(dict(r))
