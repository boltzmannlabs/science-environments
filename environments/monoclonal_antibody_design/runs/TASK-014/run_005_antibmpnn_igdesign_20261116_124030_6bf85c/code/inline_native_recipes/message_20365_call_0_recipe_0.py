# Stage verified inputs for both runs + hash inventory
import hashlib, shutil, os, json
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
S="/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/inputs"
files=["Osocimab-FXI.csv","6hhc_remap.pdb","6hhc_seqres.pdb"]
inv=[]
for f in files:
    src=os.path.join(S,f); dst=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign"); 
    for run in ["run_001_antibmpnn_fixed_backbone","run_002_igdesign_native_reconstruction"]:
        d=os.path.join(dst,run,"inputs",f); shutil.copy2(src,d)
        h=hashlib.sha256(open(d,'rb').read()).hexdigest()
        inv.append((run,f,h,os.path.getsize(d)))
for r,f,h,sz in inv: print(r,f,h[:16],sz)
json.dump({f:{"sha256":h,"bytes":sz,"run":r} for r,f,h,sz in inv}, open("/tmp/staged_inv.json","w"), indent=1)
# quick lineage: PDB 6HHC title check via header lines in remap
print(open(os.path.join(S,"6hhc_remap.pdb")).readline())
