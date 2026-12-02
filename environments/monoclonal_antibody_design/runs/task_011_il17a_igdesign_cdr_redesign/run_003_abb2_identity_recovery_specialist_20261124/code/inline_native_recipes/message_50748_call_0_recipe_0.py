import os, shutil, json, hashlib, csv
BASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
RUN='run_001_full_stack'
envroot='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'

def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# 1) configs/<task_id>/<run_id>.json
cfg_dir=os.path.join(envroot,'configs','task_011_il17a_igdesign_cdr_redesign')
os.makedirs(cfg_dir,exist_ok=True)
cfg={"use_subagent": True, "llm_model": "glm-5.3", "llm_version": "glm-5.3 (boltzmann_models)",
     "tokens_used": {"input_output": "~290000", "cache_reads": "~1710000"},
     "time_budget": {"minutes": "~300"}}
json.dump(cfg, open(os.path.join(cfg_dir,f'{RUN}.json'),'w'), indent=1)

# 2) src/<task_id>/<run_id>/ package
src=os.path.join(envroot,'src','task_011_il17a_igdesign_cdr_redesign',RUN)
for sub in ('code','inputs','inputs/execution_records','inputs/submitted_requests','logs'):
    os.makedirs(os.path.join(src,sub),exist_ok=True)
# code
for f in os.listdir(os.path.join(BASE,'code')):
    shutil.copy2(os.path.join(BASE,'code',f), os.path.join(src,'code',f))
# inputs
for f in ['Afasevikumab-IL17A.csv','6ppg.pdb','complex_hlf_6ppg.pdb','masks.json','native_cdrs.json','prep_complex.py']:
    shutil.copy2(os.path.join(BASE,'inputs',f), os.path.join(src,'inputs',f))
# execution records
for f in ['plan.json','remote_jobs.json']:
    shutil.copy2(os.path.join(BASE,'.execution',f), os.path.join(src,'inputs/execution_records',f.replace('plan.json','full_config.json') if f=='plan.json' else f))
shutil.copy2(os.path.join(BASE,'results/raw/boltz2_job_map.json'), os.path.join(src,'inputs/execution_records','boltz2_job_map.json'))
shutil.copy2(os.path.join(BASE,'.execution/blocker_ram.json'), os.path.join(src,'inputs/execution_records','scheduler_admission_blocker.json'))
shutil.copy2(os.path.join(BASE,'research/returns/blocker_specialist_snapshot.json'), os.path.join(src,'inputs/execution_records','specialist_dispatch_blocker.json'))
shutil.copy2(os.path.join(BASE,'results/raw/boltz2_payloads.json'), os.path.join(src,'inputs/submitted_requests','boltz2_payloads.json'))
# logs
for f in os.listdir(os.path.join(BASE,'logs')):
    shutil.copy2(os.path.join(BASE,'logs',f), os.path.join(src,'logs',f))
with open(os.path.join(src,'inputs/submitted_requests','README.md'),'w') as f:
    f.write("boltz2_payloads.json holds the exact 13 submitted sequence pairs (4 excluded transcription/service attempts are documented in execution_records/boltz2_job_map.json). AntiBMPNN requests are recorded in execution_records/remote_jobs.json.\n")
# workflow.md
shutil.copy2(os.path.join(BASE,'results/report.md'), os.path.join(src,'workflow.md'))
print("src package written")