# Check the ACCEPTED prior AntiBMPNN input's numbering scheme (sequential vs IMGT-with-icodes)
f='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/wf3_antibmpnn/scaffold_seqnumbered_0000.pdb'
ic=0; n=0; mx=0
order=[]
for l in open(f):
    if l.startswith('ATOM'):
        n+=1
        if l[27]!=' ': ic+=1
        k=l[22:27].strip()
        if k not in order: order.append(k)
print('atoms:',n,'with icodes:',ic)
print('chain C first 12 keys:',[k for k in order if True][:12])
nums=[int(''.join(c for c in k if c.isdigit())) for k in order]
print('max resnum:',max(nums),'n residues:',len(order))
