import json, sqlite3, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
imp=json.load(open(R+'/execution/fresh_review_return_import.json'))
for f in imp['findings']:
    f['basis']=f['claim'][:240]
    f['sources']=['result_review_fresh_postval.json (native sa-0-3f71b7b4)', 'review_manifest_v3.sha256']
    f.pop('evidence',None)
json.dump(imp,open(R+'/execution/fresh_review_return_import.json','w'),indent=1)
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','execution/fresh_review_return_import.json'],capture_output=True,text=True,cwd=R)
print('import:',r.stdout.strip() or r.stderr.strip()[-250:])
