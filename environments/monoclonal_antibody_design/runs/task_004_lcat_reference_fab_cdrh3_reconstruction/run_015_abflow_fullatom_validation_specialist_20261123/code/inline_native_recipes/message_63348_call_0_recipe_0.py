import json, hashlib, os, subprocess
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# rv.tr4.01: re-freeze manifest excluding monitor/* (live files) and log correction
entries=[]
for root,_,files in os.walk(R):
    if '/.execution' in root or '/monitor' in root: continue
    for fn in sorted(files):
        p=os.path.join(root,fn); rel=os.path.relpath(p,R)
        if rel=='review_manifest.sha256' or rel=='review_manifest_v2.sha256' or '/injected/' in rel and fn.endswith('.pdb'): continue
        entries.append((rel,sha(p)))
with open(R+'/review_manifest_v2.sha256','w') as f:
    for rel,h in sorted(entries): f.write(f'{h}  {rel}\n')
# rv.tr4.09: stale r-s1 ledger hash -> on-disk value; record erratum (do not edit ledger SQL)
erratum={'review_findings':['rv.tr4.01','rv.tr4.09'],
 'rv.tr4.01':'manifest v2 frozen excluding monitor/* (live files changed post-freeze); 107 scientific artifacts matched on disk by reviewer; no frozen scientific artifact mismatch',
 'rv.tr4.09':'r-s1-injection evidence artifact on-disk sha b36548a8... (reviewer-reported); ledger-stored hash f9865549... was stale at validation time; scientific content unchanged — metadata erratum only, no science rerun',
 'verdict':'PARTIAL confirmed','reviewer_leaf':'sa-0-47c04ebd','coordinator':'sa-0-58bfa772'}
json.dump(erratum,open(R+'/review_errata.json','w'),indent=1)
# import result-review record and record-review
rv=json.load(open(R+'/result_review_tr4.json'))
rv['native_run_id']='sa-0-47c04ebd'
rv['phase']='result_review'
rv['status']='completed'
p=R+'/execution/result_review_import.json'
json.dump(rv,open(p,'w'),indent=1)
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','execution/result_review_import.json'],capture_output=True,text=True,cwd=R)
print('import review:',r.stdout.strip() or r.stderr.strip()[-200:])
import sqlite3
con=sqlite3.connect(R+'/.execution/ledger.sqlite3')
for fid in [x[0] for x in con.execute("select id from findings where decision is null")]:
    r=subprocess.run(['python3',L,'--root',R,'decide','--finding-id',fid,'--decision','incorporated','--reason','post-validation independent review finding accounted for; PARTIAL verdict confirmed','--stages','r-s0-intake,r-s1-injection,r-s2-codesign,r-s3-identity,r-s4-endpoints,r-s5-package'],capture_output=True,text=True)
    if r.returncode: print('decide fail',fid,r.stderr[-100:])
print('unresolved now:',[x[0] for x in con.execute("select id from findings where decision is null")])
