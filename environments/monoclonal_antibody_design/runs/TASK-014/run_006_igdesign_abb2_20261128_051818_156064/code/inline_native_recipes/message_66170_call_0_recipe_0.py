from sci_tools import terminal
print("=== igdesign repo run entry ===")
print(terminal("ls /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ | head -40; echo ---; ls /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/; echo ---; ls -la /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt")["output"])
print("=== env check ===")
print(terminal("/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c 'import torch,sys; print(sys.version); print(torch.__version__, torch.cuda.is_available())' 2>&1")["output"])
print("=== prepared inputs hashes ===")
import hashlib,os
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/"
for f in ["fv_osocimab.pdb","6hhc_remap.pdb","6hhc_seqres.pdb","Osocimab-FXI.csv"]:
    d=open(B+f,"rb").read(); print(f,len(d),hashlib.sha256(d).hexdigest())
print("=== prior scipy/numpy check ===")
print(terminal("python3 -c 'import numpy; print(numpy.__version__)'; /home/boltzmann10/anaconda3/envs/igdesign/bin/python -c 'import numpy,yaml; print(numpy.__version__)' 2>&1")["output"])