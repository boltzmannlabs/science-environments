p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/finalize_package.py'
s=open(p).read().replace("raw/scrmsd_all.json","raw/scrmsd_all_r1.json")
open(p,'w').write(s)
