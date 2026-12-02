import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
# Restore v3's PACK evidence bytes from the frozen evidence record? The record holds only hashes, not bytes.
# Find the exact validated bytes: they were the user-facing files BEFORE the latest narrative edit.
# We still have them in the v2 results tree's earlier copies? Check candidates by hash from stage evidence.
import sqlite3
c=sqlite3.connect(V3/'.execution/ledger.sqlite3')
ev=json.loads(c.execute("select evidence from stages where id='PACK'").fetchone()[0])
targets={pathlib.Path(a['path']).name:a['sha256'] for a in ev['artifacts']}
print('validated targets:',{k:v[:12] for k,v in targets.items()})
# search all copies under BASE for matching bytes
found={}
for p in BASE.rglob('report.md'):
 try:
  h=sha(p)
  if h==targets.get('report.md'): found['report.md']=str(p)
 except Exception: pass
for p in BASE.rglob('run.json'):
 try:
  h=sha(p)
  if h==targets.get('run.json'): found['run.json']=str(p)
 except Exception: pass
print('matching validated copies:',found)
