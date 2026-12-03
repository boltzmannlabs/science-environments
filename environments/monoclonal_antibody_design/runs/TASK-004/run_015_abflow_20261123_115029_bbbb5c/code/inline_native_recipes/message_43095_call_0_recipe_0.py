R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
seen=[]
for l in open(R+'/runs/s1_adapter/antibody_HL_masked.pdb'):
    if l.startswith('ATOM') and l[21]=='C':
        k=l[22:27].strip()
        if k not in seen: seen.append(k)
print('first 8 chain-C keys:',seen[:8])
print('has key 1:','1' in seen)
