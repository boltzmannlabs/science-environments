import hashlib
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/tnfrsf9_results/report.md'
s=open(p).read().replace('| hcdr123 rank3 | GYTFTDYW | IYPGDSYT | ARGEGVFDY | 5 | 0.293 |','| hcdr123 rank3 | GYTFTDYW | IYPGDSYT | ARGEGVFDY | 4 | 0.293 |')
open(p,'w').write(s)
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
print('restored prior validated hash',h, h=='d8367870ef36e41287621d35490b65fde6c1d3f28d76fefd825a440e93b6b948')
