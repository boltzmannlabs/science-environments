# 16.4 A post-fit framework RMSD is NOT a rigid transform -> the struct_only CSP model REFOLDED everything,
# and H3 geometry collapsed (CA-CA 0.27-6.74 with collapsed residues). This is the model's genuine folding attempt
# on a bridge-conditioned input, but output quality is physically invalid at the H3 (compressed chain).
# Check more carefully: maybe residue ORDER/numbering in writer is string-sorted (known artifact).
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261123T111449Z' # wrong path guard
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
import numpy as np
def cas(path,chain):
    out=[]
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            out.append((l[22:27].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
    return out
for f in ('5bv7_original.pdb','5bv7.pdb'):
    c=cas(NEW+'/runs/s7_csp/smoke/'+f,'C')
    print(f,'first 8 keys in FILE ORDER:',[k for k,_ in c[:8]])
    d=[np.linalg.norm(c[i+1][1]-c[i][1]) for i in range(len(c)-1)]
    print(' ','file-order CA-CA min/max: %.2f/%.2f'%(min(d),max(d)))
