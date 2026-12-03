import shutil,os,hashlib,json
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
SRC="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/"
W="/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/code/run_igdesign_mmap.py"
for f in ["6hhc_seqres.pdb","6hhc_remap.pdb","fv_osocimab.pdb","Osocimab-FXI.csv"]:
    shutil.copy2(SRC+f, R+"/inputs/"+f)
shutil.copy2(W,R+"/code/run_igdesign_mmap.py")
print({f:hashlib.sha256(open(R+"/inputs/"+f,"rb").read()).hexdigest() for f in os.listdir(R+"/inputs") if f.endswith(('.pdb','.csv'))})
import subprocess
r=subprocess.run(["/home/boltzmann10/anaconda3/envs/igdesign/bin/python","-m","py_compile",R+"/code/run_igdesign_mmap.py"],capture_output=True,text=True)
print("compile",r.returncode,r.stderr[:300])