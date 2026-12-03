import sys
sys.path.insert(0,'/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code')
import run_igdesign_mmap as w
import torch
sd=torch.load('/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt',map_location='cuda:0')
print('LOADED keys',len(sd.keys()),'hyper_parameters',list(sd['hyper_parameters'].keys())[:5])
