import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
# CRITICAL pilot inspection: does the generated output fill the H3 gap? what numbering?
def chains_and_keys(path):
    info={}
    for l in open(path):
        if l.startswith('ATOM'):
            ch=l[21]; k=l[22:27].strip()
            info.setdefault(ch,[])
            if not info[ch] or info[ch][-1]!=k: info[ch].append(k)
    return info
ref=chains_and_keys(NEW+'/runs/s2_agcdr/out/reference/input_structure.pdb')
print('REFERENCE (processed input):')
for ch,keys in ref.items():
    print(' chain',ch,'residues',len(keys),'first/last',keys[0],keys[-1])
    if ch=='C':
        # find the gap
        jumps=[(keys[i],keys[i+1]) for i in range(len(keys)-1)]
        print('  C jumps:',[j for j in jumps if not (j[0].isdigit() and j[1].isdigit() and int(j[1])==int(j[0])+1)][:8])
gen=chains_and_keys(NEW+'/runs/s2_agcdr/out/generated_structures/generated_sample_1.pdb')
print('GENERATED sample_1:')
for ch,keys in gen.items():
    print(' chain',ch,'residues',len(keys),'first/last',keys[0],keys[-1])
    if ch=='C':
        jumps=[(keys[i],keys[i+1]) for i in range(len(keys)-1)]
        print('  C jumps:',[j for j in jumps if not (j[0].isdigit() and j[1].isdigit() and int(j[1])==int(j[0])+1)][:8])
# did chain C gain residues between 104 and 118?
refC=ref.get('C',[]); genC=gen.get('C',[])
between_ref=[k for k in refC if k.isdigit() and 104<int(k)<118 or (k[:-1].isdigit() and 104<int(k[:-1])<118)]
between_gen=[k for k in genC if k.isdigit() and 104<int(k)<118 or (k[:-1].isdigit() and 104<int(k[:-1])<118)]
print('reference C tokens in (104,118):',between_ref)
print('generated  C tokens in (104,118):',between_gen)
