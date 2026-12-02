import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# check current check-complete hashes before touching anything
r=subprocess.run(['python3',L,'--root',R,'check-complete'],capture_output=True,text=True)
print('current:',r.stdout.strip())
# The fresh review is a native return; import it as a return so findings are registered.
d=json.load(open(R+'/result_review_fresh_postval.json'))
imp={'worker':'monoclonal-evidence-reviewer-v2','phase':'result_review','status':'completed',
 'native_run_id':'sa-0-3f71b7b4','parent_native_run_id':'sa-0-d19e5ae5','entry_native_run_id':'sa-0-636eee10',
 'findings':[{'id':f['finding_id'],'severity':f.get('severity'),'claim':f['claim']} for f in d['findings']]}
json.dump(imp,open(R+'/execution/fresh_review_return_import.json','w'),indent=1)
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','execution/fresh_review_return_import.json'],capture_output=True,text=True,cwd=R)
print('import:',r.stdout.strip() or r.stderr.strip()[-200:])
