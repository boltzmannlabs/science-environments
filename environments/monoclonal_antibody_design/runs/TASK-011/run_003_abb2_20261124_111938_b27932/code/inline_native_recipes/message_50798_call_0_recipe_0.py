import os, json, hashlib, csv
envroot='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
src=os.path.join(envroot,'src','task_011_il17a_igdesign_cdr_redesign','run_001_full_stack')
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def rel(p): return os.path.relpath(p, src)
# refresh inventories with final files
arts=[]
for root,dirs,files in os.walk(src):
    for f in files:
        p=os.path.join(root,f)
        if 'saved_artifacts' in f: continue
        arts.append({'path':rel(p),'bytes':os.path.getsize(p),'sha256':sha(p)})
with open(os.path.join(src,'inputs/saved_artifacts.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(arts)
print("saved_artifacts rows:",len(arts))
# update run.yaml scientific sha (run.json unchanged since; verify)
res=os.path.join(envroot,'results','task_011_il17a_igdesign_cdr_redesign','run_001_full_stack')
print("run.json sha:", sha(os.path.join(res,'run.json')))
# benchmark comparison.md + figures dir
bdir=os.path.join(envroot,'benchmark','monoclonal_antibody_design','task_011_il17a_igdesign_cdr_redesign')
os.makedirs(os.path.join(bdir,'figures'),exist_ok=True)
print("benchmark dir ready:", sorted(os.listdir(bdir)))