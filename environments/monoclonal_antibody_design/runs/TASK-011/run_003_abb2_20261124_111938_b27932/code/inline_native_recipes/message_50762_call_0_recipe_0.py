import os, shutil, json, hashlib
BASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
envroot='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
src=os.path.join(envroot,'src','task_011_il17a_igdesign_cdr_redesign','run_001_full_stack')
pairs=[('.execution/remote_jobs.json','remote_jobs.json'),
       ('results/raw/boltz2_job_map.json','boltz2_job_map.json'),
       ('.execution/blocker_ram.json','scheduler_admission_blocker.json'),
       ('research/returns/blocker_specialist_snapshot.json','specialist_dispatch_blocker.json'),
       ('.execution/scheduler_admission_note.json','scheduler_admission_note.json')]
for f,d in pairs:
    shutil.copy2(os.path.join(BASE,f), os.path.join(src,'inputs/execution_records',d))
shutil.copy2(os.path.join(BASE,'results/raw/boltz2_payloads.json'), os.path.join(src,'inputs/submitted_requests','boltz2_payloads.json'))
with open(os.path.join(src,'inputs/submitted_requests','README.md'),'w') as f:
    f.write("boltz2_payloads.json holds the exact 13 submitted sequence pairs (4 excluded transcription/service attempts documented in execution_records/boltz2_job_map.json). AntiBMPNN requests recorded in execution_records/remote_jobs.json.\n")
for f in os.listdir(os.path.join(BASE,'logs')):
    shutil.copy2(os.path.join(BASE,'logs',f), os.path.join(src,'logs',f))
shutil.copy2(os.path.join(BASE,'results/report.md'), os.path.join(src,'workflow.md'))
print("src package complete:", sorted(os.listdir(src)))

res=os.path.join(envroot,'results','task_011_il17a_igdesign_cdr_redesign','run_001_full_stack')
os.makedirs(os.path.join(res,'raw'), exist_ok=True)
os.makedirs(os.path.join(res,'structures'), exist_ok=True)
for f in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','metrics.json','benchmark_comparison.csv']:
    shutil.copy2(os.path.join(BASE,'results',f), os.path.join(res,f))
for f in os.listdir(os.path.join(BASE,'results/raw')):
    shutil.copy2(os.path.join(BASE,'results/raw',f), os.path.join(res,'raw',f))
for f in os.listdir(os.path.join(BASE,'results/structures')):
    shutil.copy2(os.path.join(BASE,'results/structures',f), os.path.join(res,'structures',f))
print("results package complete:", sorted(os.listdir(res)), "| structures:", len(os.listdir(os.path.join(res,'structures'))), "| raw:", len(os.listdir(os.path.join(res,'raw'))))