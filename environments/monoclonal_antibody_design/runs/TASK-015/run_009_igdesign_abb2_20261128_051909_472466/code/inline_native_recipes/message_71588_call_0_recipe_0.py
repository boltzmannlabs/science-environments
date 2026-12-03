import json, subprocess, sqlite3, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
spec=json.loads(c.execute("select spec from stages where id='PACKAGE'").fetchone()[0])
new=dict(spec); new['id']='PACKAGE_R3'
new['parameters']=dict(spec['parameters']); new['parameters']['restoration']='post-traceability-invalidate restore; identical scientific outputs, alias provenance recorded in final manifest'
new['outputs']=[{'path':'results/il36r_results/'+d} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]
stg=ROOT+'/research/PACKAGE_R3_stage.json'; open(stg,'w').write(json.dumps(new,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'replace-stage','--stage','PACKAGE','--file',stg,'--archive-overwritten-output','--reason','Restore terminal package stage after traceability-only invalidate; distinct restoration parameter, byte-identical outputs; no science rerun.'],capture_output=True,text=True)
print('replace',r.returncode,(r.stdout+r.stderr).strip())
