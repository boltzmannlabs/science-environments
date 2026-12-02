import os, shutil, json, hashlib
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
RUN='run_002_benchmark_recovery'
DEST=REC+'/'+RUN
os.makedirs(DEST,exist_ok=True)
# Organize under a versioned environment run: results + src + config-like run.json
for sub in ['results','src','logs']:
    os.makedirs(DEST+'/'+sub,exist_ok=True)
# copy results bundle (all deliverables)
for f in os.listdir(REC+'/il17a_results'):
    shutil.copyfile(REC+'/il17a_results/'+f, DEST+'/results/'+f)
# copy code as src/code
os.makedirs(DEST+'/src/code',exist_ok=True)
for f in os.listdir(REC+'/code'):
    if f.endswith('.py'): shutil.copyfile(REC+'/code/'+f,DEST+'/src/code/'+f)
# copy research returns and key records as src/execution_records
os.makedirs(DEST+'/src/execution_records',exist_ok=True)
for f in ['RECOVERY_ASSIGNMENT.json','.execution/plan.json','.execution/review_manifest_v1.json','.execution/final_review.json']:
    b=os.path.basename(f); shutil.copyfile(REC+'/'+f, DEST+'/src/execution_records/'+b)
run={'task_id':'task_011_il17a_igdesign_cdr_redesign','run_id':RUN,
 'recovery_root':REC,'model':'hy4-flash-free','provider':'opencode-go',
 'plan_sha256':'1e9da703572833f7b1b69ae7e0864d8383069077e1ef52708858ab1f49552ef0',
 'results_sha256':'282d81df5966573f0acda935c6d829dc09798ea826b48aa1172b70161264bc0f',
 'review':'accept_with_notes','recovery_complete':True,
 'scope':'IL-17A exact target arm BLOCKED (missing experimental complex); executed work = source reconciliation + antigen-free ABB2 native-control geometry on 6PPG/IL-17F; no IL-17A binding evidence.',
 'paths':{'results':RUN+'/results','src':RUN+'/src'}}
json.dump(run,open(DEST+'/results/run.json','w'),indent=2)
print('run package:',DEST)
print('counts:',len(os.listdir(DEST+'/results')),len(os.listdir(DEST+'/src/code')))
