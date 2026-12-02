# Which 16 residues move? Exactly the designable CDR set (35 designable residues per preprocessing)?
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
import numpy as np
def parse(path):
    atoms=[]
    for l in open(path):
        if l.startswith('ATOM'):
            atoms.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),float(l[30:38]),float(l[38:46]),float(l[46:54])))
    return atoms
ref=parse(NEW+'/runs/s2_agcdr/out/reference/input_structure.pdb')
m1=parse(NEW+'/runs/s2_agcdr/out/generated_structures/generated_sample_1.pdb')
# per-chain moved residues
for ch in ('A','B','C'):
    rc={(a[1],a[2]):np.array([a[4],a[5],a[6]]) for a in ref if a[0]==ch}
    mc={(a[1],a[2]):np.array([a[4],a[5],a[6]]) for a in m1 if a[0]==ch}
    moved=[k for k in rc if k in mc and np.linalg.norm(rc[k]-mc[k])>1.0]
    movedCA=sorted({k[0] for k in moved})
    print('chain',ch,'moved residues:',len(movedCA), movedCA)
    # antigen/light displacement sanity
print()
# KEY QUESTION: was the 19-res H3 gap filled? VH len 107 = 126-19 => NOT filled.
# CDR RMSD ~17-22 A reported by tool. The VH 'gap' (104->118) persisted in output.
# Confirm output VH numbering has the 104->118 jump:
ks=[]
for a in m1:
    if a[0]=='A' and a[1] not in ks: ks.append(a[1])
nums=[int(k) for k in ks]
gaps=[(nums[i],nums[i+1]) for i in range(len(nums)-1) if nums[i+1]!=nums[i]+1]
print('VH numbering gaps in output:',gaps)
