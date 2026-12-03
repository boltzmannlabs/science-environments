p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/finalize_package.py'
s=open(p).read()
for a,b in [('selected_candidates_r1.json','selected_candidates.json'),('all_aar_r1.json','all_aar.json'),('scrmsd_all_r1.json','scrmsd_all.json'),('selected_sequences_r1.json','selected_sequences_r1.json')]:
    s=s.replace(a,b)
open(p,'w').write(s)
