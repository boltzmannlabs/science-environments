import sys
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE, kabsch
import numpy as np
st = parse_protein('agcdr_raw/extracted/generated_structures/generated_sample_1.pdb')
chains = {}
for key, r in st.items():
    ch, rs = key[0], key[1]
    chains.setdefault(ch, {})[rs] = r
# normalize VL numbering: resSeq-120 -> 1..107
vl = {rs-120: r for rs, r in chains['B'].items()}
vh = chains['A']
parent = parse_protein('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/inputs/study_framework_scfv.pdb')
pres = list(parent.values())
PVH, PVL = pres[:120], pres[135:]
CDRS_H = [(26,33),(51,58),(97,109)]; CDRS_L = [(24,29),(50,55),(89,97)]
def fw(gen, par, cdrs):
    P,Q=[],[]
    for i, pr in enumerate(par):
        pos=i+1
        if any(lo<=pos<=hi for lo,hi in cdrs): continue
        if pos in gen and 'CA' in gen[pos]['atoms']:
            P.append(np.array(gen[pos]['atoms']['CA'])); Q.append(np.array(pr['atoms']['CA']))
    P,Q=np.array(P),np.array(Q)
    return kabsch(P,Q)[2], len(P)
r1,n1 = fw(vh, PVH, CDRS_H); r2,n2 = fw(vl, PVL, CDRS_L)
print(f'framework CA RMSD — VH {r1:.3f} A ({n1} res), VL {r2:.3f} A ({n2} res)')
for c, cdrs, name, off in [(vh, CDRS_H, 'H', 0), (vl, CDRS_L, 'L', 0)]:
    seq = ''.join(THREE2ONE[c[k]['resn']] for k in sorted(c))
    for lo,hi in cdrs:
        print(f'{name}{lo}-{hi}: {seq[lo-1:hi]}')
# also verify antigen is exact study antigen sequence
ag = chains['C']
agseq = ''.join(THREE2ONE[ag[k]['resn']] for k in sorted(ag))
print('ag len', len(agseq), 'resseq', min(ag), '-', max(ag))
print('ag starts', agseq[:15])
