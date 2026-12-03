import json, hashlib, os, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# leaf records -> import adapters: task-root scoped, originals preserved byte-for-byte
ids={'antigen_tr4.json':'sa-0-97f54ed3','scout_tr4.json':'sa-1-4921d397','benchmark_tr4.json':'sa-2-1e7c939e','workflow_tr4.json':'sa-0-ee74a30d','review_tr4.json':'sa-0-148bad67'}
os.makedirs(R+'/research/ledger_imports',exist_ok=True)
for fn,nid in ids.items():
    src=R+'/research/'+fn
    d=json.load(open(src))
    d['native_run_id']=nid
    orig=[a for a in d.get('artifacts',[]) if not a.get('path','').startswith(R)]
    keep=[a for a in d.get('artifacts',[]) if a.get('path','').startswith(R)]
    d['external_sources_preserved']=orig
    d['artifacts']=keep if keep else [{'path':'research/'+fn,'sha256':sha(src),'note':'original preserved byte-for-byte'}]
    d['import_note']='Operator adapter: original record preserved byte-for-byte; external paths retained as source provenance (ledger artifact() is task-root scoped); findings verbatim.'
    out=R+'/research/ledger_imports/'+fn
    json.dump(d,open(out,'w'),indent=1)
    r=subprocess.run(['python3',L,'--root',R,'import-return','--file','research/ledger_imports/'+fn],capture_output=True,text=True,cwd=R)
    print(fn,'->',(r.stdout.strip() or r.stderr.strip()[-160:]))
import sqlite3
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
print('returns:',con.execute('select count(*) from returns').fetchone()[0],'findings:',con.execute('select count(*) from findings').fetchone()[0])
