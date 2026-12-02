import json, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# inspect a prior plan from the old ledger as template (read-only)
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-c",f"""
import sqlite3,json
db=sqlite3.connect('file:{ORIG}/.execution/ledger.sqlite3?mode=ro',uri=True)
v=db.execute(\"select value from meta where key='plan'\").fetchone()[0]
p=json.loads(v)
print('workflows:',[w['id'] for w in p['workflows']])
print('endpoints:',[e['id'] for e in p['endpoints']][:40])
print('stages:',[(s['id'],s['workflow']) for s in p['stages']][:40])
print('FIRST STAGE:',json.dumps(p['stages'][0],indent=1)[:1600])
print('FIRST ENDPOINT:',json.dumps(p['endpoints'][0],indent=1)[:800])
"""],capture_output=True,text=True)
print(r.stdout[:4000],r.stderr[:400])