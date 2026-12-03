import os, shutil, hashlib, json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
RUN='run_001_full_stack'
DEST=os.path.join(ROOT,'results',RUN)
os.makedirs(DEST,exist_ok=True)
# Copy the validated scientific deliverables into the requested <run_id>/ package (additive; originals stay).
for name in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','metrics.json','benchmark_comparison.csv','benchmark_comparison_v4.csv','structures','raw']:
    src=os.path.join(ROOT,'results',name)
    dst=os.path.join(DEST,name)
    if os.path.isdir(src):
        if os.path.exists(dst): shutil.rmtree(dst)
        shutil.copytree(src,dst)
    else:
        shutil.copyfile(src,dst)
print('copied into',DEST)
print('top:',sorted(os.listdir(DEST)))
