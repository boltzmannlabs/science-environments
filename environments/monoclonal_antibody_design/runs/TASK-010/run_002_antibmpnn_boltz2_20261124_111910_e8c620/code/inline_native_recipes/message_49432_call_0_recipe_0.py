import sqlite3
db=sqlite3.connect('.execution/ledger.sqlite3')
rows=db.execute("SELECT id,decision FROM findings").fetchall()
und=[r[0] for r in rows if not r[1]]
print('total', len(rows), '| undecided:', und)
