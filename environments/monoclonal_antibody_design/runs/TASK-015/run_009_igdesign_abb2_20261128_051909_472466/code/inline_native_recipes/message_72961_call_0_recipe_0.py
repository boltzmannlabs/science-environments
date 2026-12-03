PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
p=PHASE+'/src/code/eval_abb2_scrmsd.py'; s=open(p).read()
s=s.replace("refpdb = structs/'reference.pdb'","refpdb = structs/'native_reference.pdb'")
s=s.replace("if m['member_id']=='reference': continue","if m['member_id']=='native_reference': continue")
s=s.replace("if member['member_id']=='reference' else True","if member['member_id']=='native_reference' else True")
open(p,'w').write(s)
print('patched native member id')
