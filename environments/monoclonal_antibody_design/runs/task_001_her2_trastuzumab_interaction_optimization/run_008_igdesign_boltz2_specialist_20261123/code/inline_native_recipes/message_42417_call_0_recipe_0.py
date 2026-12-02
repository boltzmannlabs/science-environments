import sqlite3, subprocess
LEDGER='/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution'
db=sqlite3.connect('.execution/ledger.sqlite3')
rows=[r[0] for r in db.execute('SELECT id FROM findings ORDER BY id')]
decided={r[0] for r in db.execute("SELECT id FROM findings WHERE decision IS NOT NULL AND decision!=''")}
pending=[f for f in rows if f not in decided]
print('pending:',len(pending))
# decisions file retained from previous attempt (all 68 entries)
import json, pathlib
D=pathlib.Path('/tmp/task001_decisions.txt')
if not D.exists():
    raise SystemExit('decision table missing')
dec={line.split('|')[0]:line.split('|')[1:] for line in D.read_text().strip().splitlines()}
fails=[]
for fid in pending:
    parts=dec[fid]
    decision,reason,stages=parts[0],parts[1],parts[2]
    args=LEDGER.split()+['decide','--finding-id',fid,'--decision',decision,'--reason',reason,'--stages']+stages.split(',')
    r=subprocess.run(args,capture_output=True,text=True)
    if r.returncode: fails.append((fid,r.stderr[-200:]))
print('failures:',fails)
r=subprocess.run(LEDGER.split()+['check-complete'],capture_output=True,text=True)
print(r.stdout[:600])
