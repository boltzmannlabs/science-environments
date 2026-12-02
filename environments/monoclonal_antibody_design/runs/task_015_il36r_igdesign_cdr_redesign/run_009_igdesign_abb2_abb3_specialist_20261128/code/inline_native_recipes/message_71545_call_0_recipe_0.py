import json, subprocess, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev=json.load(open(ROOT+'/research/PACKAGE_evidence.json'))
for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']:
    ev['artifacts'].append({'path':'il36r_results/'+d,'sha256':sha(ROOT+'/il36r_results/'+d)})
open(ROOT+'/research/PACKAGE_evidence.json','w').write(json.dumps(ev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'validate','--stage','PACKAGE','--evidence','research/PACKAGE_evidence.json'],capture_output=True,text=True)
print('re-validate',r.returncode,(r.stdout+r.stderr).strip())
r=subprocess.run(['python3',LED,'--root',ROOT,'status'],capture_output=True,text=True)
d=json.loads(r.stdout); print('complete',d['completion']['complete'],'reasons',d['completion']['reasons'][:10])
