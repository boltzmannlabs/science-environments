# Prepare the AntiBMPNN realization input: the CSP-folded complex (full 5bv7.pdb output).
# The folded backbone has IMGT numbering from the writer. H3 window = tokens 105..117 (19 residues, one-based positions in file).
# AntiBMPNN residue_positions_to_design uses ONE-BASED residue indices in the INPUT PDB numbering order.
# Our chain C file order: residues 2..129 IMGT (126 res). The H3 tokens are file positions... compute:
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
order=[]
for l in open(NEW+'/runs/s7_csp/smoke/5bv7.pdb'):
    if l.startswith('ATOM') and l[21]=='C':
        k=l[22:27].strip()
        if k not in order: order.append(k)
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
pos=[i+1 for i,k in enumerate(order) if k in H3]
print('chain C residues:',len(order))
print('H3 one-based file positions:',pos, 'count:',len(pos))
print('contiguous?',pos==list(range(pos[0],pos[-1]+1)))
