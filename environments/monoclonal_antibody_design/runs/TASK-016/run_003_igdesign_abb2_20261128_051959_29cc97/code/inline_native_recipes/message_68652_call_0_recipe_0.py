p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/run_abb3lm_only.py'
s=open(p).read().replace("raw/selected_sequences.json","raw/selected_sequences_r1.json").replace("raw/abb3lm_meta.json","raw/abb3lm_meta.json")
open(p,'w').write(s)
