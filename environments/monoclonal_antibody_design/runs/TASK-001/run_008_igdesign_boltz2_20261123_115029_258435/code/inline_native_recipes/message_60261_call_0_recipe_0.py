import json, sqlite3
from pathlib import Path
HOME=Path('/home/boltzmann10/.sci')
for rid in ['sa-0-bde83b04','sa-0-f3f92062']:
    d=json.loads((HOME/'subagent-runs'/f'{rid}.json').read_text())
    print(rid,'started_at:',d.get('started_at'),'finished_at:',d.get('finished_at'))
db=sqlite3.connect('file:/tmp/t1_rebuild_rehearsal/execution_closure_v2/.execution/ledger.sqlite3')
mx=max(r[0] for r in db.execute("SELECT updated FROM stages WHERE state='completed' AND superseded_by IS NULL"))
print('max active stage updated:',mx)
import datetime
print('  as UTC:',datetime.datetime.utcfromtimestamp(mx))
