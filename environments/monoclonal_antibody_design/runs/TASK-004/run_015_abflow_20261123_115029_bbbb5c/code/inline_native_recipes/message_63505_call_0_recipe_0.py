import json, hashlib, os, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# re-import the five authentic research packets (same adapter files, same IDs) + result review
ids={'antigen_tr4.json':'sa-0-97f54ed3','scout_tr4.json':'sa-1-4921d397','benchmark_tr4.json':'sa-2-1e7c939e','workflow_tr4.json':'sa-0-ee74a30d','review_tr4.json':'sa-0-148bad67'}
for fn,nid in ids.items():
    p=R+'/research/ledger_imports/'+fn
    if not os.path.exists(p): print('missing',fn); continue
    r=subprocess.run(['python3',L,'--root',R,'import-return','--file','research/ledger_imports/'+fn],capture_output=True,text=True,cwd=R)
    print(fn,'->',(r.stdout.strip() or r.stderr.strip()[-140:]))
# result review leaf
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','execution/result_review_import.json'],capture_output=True,text=True,cwd=R)
print('result review ->',(r.stdout.strip() or r.stderr.strip()[-140:]))
import sqlite3
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('returns:',con.execute('select count(*) from returns').fetchone()[0],'findings:',con.execute('select count(*) from findings').fetchone()[0])
