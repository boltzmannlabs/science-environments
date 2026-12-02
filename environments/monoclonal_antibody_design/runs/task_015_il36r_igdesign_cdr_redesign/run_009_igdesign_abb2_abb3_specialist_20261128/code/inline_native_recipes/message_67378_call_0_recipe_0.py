import sqlite3,sys
c=sqlite3.connect(sys.argv[1]+'/.execution/ledger.sqlite3')
print([(r[0],r[1]) for r in c.execute("select id,state from stages where id like 'W2_100%'")])
