p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/run_predictors.py'
s=open(p).read()
s=s.replace("e['HF_HUB_OFFLINE']='1'; e['TRANSFORMERS_OFFLINE']='1'","e.pop('HF_HUB_OFFLINE',None); e.pop('TRANSFORMERS_OFFLINE',None)  # cached ProtT5 weights available")
open(p,'w').write(s)
print('patched', "HF_HUB_OFFLINE" in s)
