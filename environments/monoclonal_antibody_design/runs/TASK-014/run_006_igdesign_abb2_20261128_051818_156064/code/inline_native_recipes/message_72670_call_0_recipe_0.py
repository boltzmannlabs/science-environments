from sci_tools import terminal
import shutil,os,hashlib
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
P=os.path.dirname(N)
# copy byte-identical structure + verified wrapper
for src,dst in [(P+"/inputs/6hhc_seqres.pdb",N+"/src/inputs/6hhc_seqres.pdb"),(P+"/code/run_igdesign_mmap.py",N+"/src/code/run_igdesign_mmap.py")]:
    shutil.copy2(src,dst); print(os.path.basename(dst),hashlib.sha256(open(src,'rb').read()).hexdigest()==hashlib.sha256(open(dst,'rb').read()).hexdigest())
print("gpu",terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader")["output"].strip())
cmd="cd %s && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock env -u PYTHONHOME -u VIRTUAL_ENV -u PYTHONPATH PYTHONPATH=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign:/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src /home/boltzmann10/anaconda3/envs/igdesign/bin/python src/code/run_igdesign_mmap.py src/inputs/armB_hcdr3_t030.yaml > src/logs/armB_generate.log 2>&1; echo RC=$;"%N
o=terminal(cmd,timeout=600)
print(o["output"][-300:])
print(terminal("tail -8 %s/src/logs/armB_generate.log"%N)["output"][-1200:])
print(terminal("wc -l %s/results/raw/armB_samples.csv"%N)["output"])