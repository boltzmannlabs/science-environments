# Validate s3-realize-csp-v2 and s4-freeze in the ledger
import subprocess, json, hashlib, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# s3 evidence with versioned file manifest
out_dir=NEW+'/runs/s3_realize/out_v2'
man={'manifest_version':'s3-realize-out-v2','job':{'job_name':'AntiBMPNN','doc_id':'6b059ec98b9d410520f99fee','state':'succeeded'},
 'files':[]}
for root,_,files in os.walk(out_dir):
    for fn in sorted(files):
        p=os.path.join(root,fn)
        man['files'].append({'path':os.path.relpath(p,NEW),'sha256':sha(p),'bytes':os.path.getsize(p)})
man['file_count']=len(man['files'])
mp=NEW+'/runs/s3_realize/out_v2/out_manifest.json'
json.dump(man,open(mp,'w'),indent=1)
ev3={'outcome':'success','summary':'AntiBMPNN realization on CSP fold (job 6b059ec98b9d410520f99fee succeeded, 101 s): 32 designed heavy chains, H3 window 96-114, model antibmpnn_020; attempt-1 icode-parse failure preserved (6b059dbb...).',
 'artifacts':[{'path':'runs/s3_realize/out_v2/out_manifest.json','sha256':sha(mp)}],'endpoints':[]}
json.dump(ev3,open(NEW+'/execution/ev_s3.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s3-realize-csp-v2','--evidence',NEW+'/execution/ev_s3.json'],capture_output=True,text=True)
print('s3:',r.stdout.strip() or r.stderr.strip()[-200:])
# s4 freeze evidence
ev4={'outcome':'success','summary':'Candidate freeze BEFORE native unseal: 32 candidates (20 unique H3), ranking = AntiBMPNN sample order, hashes+timestamp recorded; native reference withheld.',
 'artifacts':[{'path':'runs/s4_freeze/freeze_manifest.json','sha256':sha(NEW+'/runs/s4_freeze/freeze_manifest.json')}],'endpoints':[]}
json.dump(ev4,open(NEW+'/execution/ev_s4.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s4-freeze','--evidence',NEW+'/execution/ev_s4.json'],capture_output=True,text=True)
print('s4:',r.stdout.strip() or r.stderr.strip()[-200:])
