import sqlite3, json, hashlib, pathlib
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
c=sqlite3.connect(V/'.execution/ledger.sqlite3')
row=c.execute("select evidence,spec from stages where id='PACK'").fetchone()
ev=json.loads(row[0]); print('prior report hash',[a['sha256'][:16] for a in ev['artifacts'] if 'report.md' in a['path']])
# find any file with that hash
target=[a['sha256'] for a in ev['artifacts'] if 'report.md' in a['path']][0]
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
found=[]
for p in BASE.rglob('report.md'):
 try:
  if hashlib.sha256(p.read_bytes()).hexdigest()==target: found.append(str(p))
 except Exception: pass
print('matching copies',found[:5])
