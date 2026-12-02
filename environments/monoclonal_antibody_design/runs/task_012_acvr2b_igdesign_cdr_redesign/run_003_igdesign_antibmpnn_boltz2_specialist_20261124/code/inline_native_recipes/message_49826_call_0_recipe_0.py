# fingerprint = identity of {operation, tool, version, parameters, seed, endpoint, required_endpoints, inputs' hashes/roles}
# My replacement kept identical scientific content -> same fingerprint as blocked original. UNIQUENESS constraint on fingerprint?
import sqlite3
db=sqlite3.connect('.execution/ledger.sqlite3')
print(db.execute("select sql from sqlite_master where name='stages'").fetchone()[0])
