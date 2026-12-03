import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
# Map output chains to roles: preprocessing says vh_chain=C (107 res), vl=B (109), antigen=A (377)
# But listing shows chain sizes: A=107, B=109, C=377. So output relabeled: A=VH, B=VL, C=antigen!
def keys_of(path,chain):
    out=[]
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain:
            k=l[22:27].strip()
            if not out or out[-1]!=k: out.append(k)
    return out
gen=NEW+'/runs/s2_agcdr/out/generated_structures/generated_sample_1.pdb'
ref=NEW+'/runs/s2_agcdr/out/reference/input_structure.pdb'
for name,path in (('gen',gen),('ref',ref)):
    print(name)
    for ch in 'ABC':
        ks=keys_of(path,ch)
        print('  chain',ch,len(ks),'residues, first/last:',ks[0] if ks else None,ks[-1] if ks else None)
# designable CDR residues = 35; VH=107 residues (our VH minus 19 gap = 126-19=107!). YES: 126-19=107
# VL=109 (our B has 109). antigen=377.
# So output chain A (107 res) = VH, chain B (109) = VL, chain C (377) = antigen.
# The VH (chain A) is 107 residues => the 19-res gap was NOT filled?? or was filled and renumbered 1..107?
# 126-19=107 => the gap was NOT filled. Let's check CDR content: extract H3-region sequence by aligning to our masked VH.
AA3TO1={"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
def seq_of(path,chain):
    seen={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            k=l[22:27].strip(); seen[k]=l[17:20].strip()
    return ''.join(AA3TO1.get(seen.get(k,'XXX'),'X') for k in sorted(seen,key=lambda x:(int(''.join(c for c in x if c.isdigit())),x)))
genA=seq_of(gen,'A')
maskedVH=None
for l in open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s1_adapter/antibody_HL_masked.pdb'):
    pass
def seq_from_pdb(path,chain):
    seen={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            k=l[22:27].strip(); seen[k]=l[17:20].strip()
    order=sorted(seen,key=lambda x:(int(''.join(c for c in x if c.isdigit())),x))
    return ''.join(AA3TO1.get(seen[k],'X') for k in order)
maskedVH=seq_from_pdb('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s1_adapter/antibody_HL_masked.pdb','C')
print('masked VH len:',len(maskedVH),' gen chain-A len:',len(genA))
print('identical:',maskedVH==genA)
if maskedVH!=genA:
    diffs=[(i,a,b) for i,(a,b) in enumerate(zip(maskedVH,genA)) if a!=b]
    print('num diffs:',len(diffs),'first 15:',diffs[:15])
