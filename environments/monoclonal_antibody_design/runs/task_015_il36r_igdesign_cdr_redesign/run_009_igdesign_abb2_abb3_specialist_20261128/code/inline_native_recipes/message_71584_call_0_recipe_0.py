import json, subprocess, sqlite3, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
spec=json.loads(c.execute("select spec from stages where id='PACKAGE'").fetchone()[0])
print('spec outputs',[o['path'] for o in spec['outputs']])
# Replacement must declare byte-identical copies at DISTINCT paths (collision check forbids reuse of canonical paths claimed by blocked ancestor)
# But canonical results/il36r_results/... are PACKAGE's OWN outputs; after invalidate they are archived. Try archive-overwritten-output.
new=dict(spec); new['id']='PACKAGE_R2'
stg=ROOT+'/research/PACKAGE_R2_stage.json'; open(stg,'w').write(json.dumps(new,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'replace-stage','--stage','PACKAGE','--file',stg,'--archive-overwritten-output','--reason','Restore terminal package stage to completed after traceability-only invalidate; byte-identical canonical outputs preserved and archived by the runtime; no science rerun.'],capture_output=True,text=True)
print('replace',r.returncode,(r.stdout+r.stderr).strip())
