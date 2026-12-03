import sqlite3
con=sqlite3.connect('.execution/ledger.sqlite3')
for r in con.execute('SELECT * FROM jobs'): print(r)
