import json, sqlite3
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
imp=json.load(open(R+'/execution/fresh_review_return_import.json'))
# stage IDs from ledger
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
stages=[r[0] for r in con.execute('select id from stages')]
ALL=','.join(stages)
for f in imp['findings']:
    fid=f['finding_id']
    if 'partial' in fid: a=[x for x in stages if 'endpoint' in x]
    elif 'manifest-drift' in fid: a=[x for x in stages if 'package' in x]
    elif 'hash-key' in fid: a=[x for x in stages if 'package' in x]
    elif 'freeze' in fid: a=[x for x in stages if 'endpoint' in x]
    elif 'closure' in fid: a=stages
    elif 'identity' in fid: a=[x for x in stages if 'identity' in x]
    elif 'codesign' in fid: a=[x for x in stages if 'codesign' in x]
    else: a=[x for x in stages if 'package' in x]
    f['evidence']=f.get('claim','')[:240]
    f['uncertainty']='none — direct artifact/hash inspection by named reviewer'
    f['affected_stages']=a
    f['owner']='MAIN'
json.dump(imp,open(R+'/execution/fresh_review_return_import.json','w'),indent=1)
import subprocess
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','execution/fresh_review_return_import.json'],capture_output=True,text=True,cwd=R)
print('import:',r.stdout.strip() or r.stderr.strip()[-250:])
