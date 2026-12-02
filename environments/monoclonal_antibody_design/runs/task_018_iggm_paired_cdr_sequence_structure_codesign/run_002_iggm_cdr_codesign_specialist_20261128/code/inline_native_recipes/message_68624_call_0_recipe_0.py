import json, pathlib, hashlib, subprocess
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
old=json.loads((V/'research/stage_PACK.json').read_text()) if (V/'research/stage_PACK.json').exists() else None
if old is None:
 import sqlite3
 c=sqlite3.connect(V/'.execution/ledger.sqlite3'); old=json.loads(c.execute("select spec from stages where id='PACK'").fetchone()[0])
new=dict(old); new['id']='PACK_V2'; new['version']=old.get('version','v1')+'+corrected_narrative_v2'
pf=V/'research/stage_PACK_V2.json'; pf.write_text(json.dumps(new,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V),'replace-stage','--stage','PACK','--file',str(pf),
 '--reason','Documentation-only correction of authoritative ledger narrative and stale run.json self-hash after NEWREV-02/07; all scientific values unchanged.'],capture_output=True,text=True)
print('replace',r.returncode,r.stdout.strip()[:250],r.stderr.strip()[:200])
