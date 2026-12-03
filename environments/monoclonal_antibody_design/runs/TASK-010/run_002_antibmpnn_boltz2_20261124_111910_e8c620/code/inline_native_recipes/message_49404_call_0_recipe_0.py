import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
rows=db.execute("SELECT id FROM findings ORDER BY id").fetchall()
ids=[r[0] for r in rows]
# Bulk dispositions
inc_all = ['ANT-002','ANT-005','ANT-009','BM-002','BM-003','BM-004','BM-005','BM-006','BM-007','BM-008','BM-009','BM-010',
 'TOOL-010-R1-001','TOOL-010-R1-002','TOOL-010-R1-003','TOOL-010-R1-006','TOOL-010-R1-007','TOOL-010-R1-008','TOOL-010-R1-009','TOOL-010-R1-010',
 'WF-001','WF-002','WF-003','WF-004','WF-005','WF-006','WF-007','WF-008','WF-009','WF-010','WF-011','WF-012',
 'REV-001','REV-002','REV-003','REV-005','REV-006','REV-007','REV-008','REV-009','REV-010','ANT-001','ANT-003','ANT-004','ANT-006','ANT-007','ANT-008','TOOL-010-R1-004','TOOL-010-R1-005','REV-004']
print(len(ids), len(inc_all), set(ids)==set(inc_all))
