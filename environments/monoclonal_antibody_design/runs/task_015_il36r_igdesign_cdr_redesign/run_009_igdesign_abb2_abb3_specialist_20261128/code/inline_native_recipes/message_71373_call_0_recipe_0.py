from collections import Counter
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/smoke/reference_abb2.pdb'
c=Counter(); first={}
for l in open(p):
    if l.startswith('ATOM'):
        ch=l[21]; c[ch]+=1; first.setdefault(ch,(l[17:20],l[22:27]))
print('chains/atoms',dict(c)); print('first per chain',first)
