import sys
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
st = parse_protein('agcdr_raw/extracted/generated_structures/generated_sample_1.pdb')
chains = {}
for key, r in st.items():
    ch, rs = key[0], key[1]
    chains.setdefault(ch, {})[rs] = r
for c in ['A','B']:
    d = chains[c]
    print(f'chain {c}: resSeq {min(d)}-{max(d)}, len {len(d)}')
# framework check vs parent (non-CDR CA positions)
import numpy as np
from collections import OrderedDict
parent = parse_protein('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/inputs/study_framework_scfv.pdb')
pres = list(parent.values())
PVH = res_vh = pres[:120]; PVL = pres[135:]
CDRS_H = [(26,33),(51,58),(97,109)]; CDRS_L = [(24,29),(50,55),(89,97)]
def fw_rmsd(gen_chain, parent_res, cdrs):
    P, Q = [], []
    for i, pr in enumerate(parent_res):
        pos = i+1
        if any(lo<=pos<=hi for lo,hi in cdrs): continue
        if pos in gen_chain and 'CA' in gen_chain[pos]['atoms'] and 'CA' in pr['atoms']:
            P.append(np.array(gen_chain[pos]['atoms']['CA'])); Q.append(np.array(pr['atoms']['CA']))
    P, Q = np.array(P), np.array(Q)
    # superpose
    from prep_design_inputs import kabsch
    R, t, rmsd = kabsch(P, Q)
    return rmsd, len(P)
r1, n1 = fw_rmsd(chains['A'], res_vh, CDRS_H)
r2, n2 = fw_rmsd(chains['B'], PVL, CDRS_L)
print(f'framework CA RMSD VH: {r1:.3f} A ({n1} res), VL: {r2:.3f} A ({n2} res)')
# CDR sequences
for c, cdrs, name in [('A', CDRS_H, 'H'), ('B', CDRS_L, 'L')]:
    d = chains[c]
    seq = ''.join(THREE2ONE[d[k]['resn']] for k in sorted(d))
    for (lo,hi) in cdrs:
        print(f'{name}{lo}-{hi}: {seq[lo-1:hi]}')
