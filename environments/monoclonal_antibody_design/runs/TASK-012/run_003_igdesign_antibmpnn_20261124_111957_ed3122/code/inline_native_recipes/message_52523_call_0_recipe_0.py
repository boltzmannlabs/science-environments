# job 6b05bae0 already bound to superseded STRUCT_boltz2 (state succeeded). Replacement stage is remote+validating? check state
import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
print(db.execute("select id,state,job_id from stages where id like 'STRUCT%'").fetchall())
print(db.execute("select id,stage,state from jobs where id='6b05bae07fb17f3eac9cbcb7'").fetchone())
