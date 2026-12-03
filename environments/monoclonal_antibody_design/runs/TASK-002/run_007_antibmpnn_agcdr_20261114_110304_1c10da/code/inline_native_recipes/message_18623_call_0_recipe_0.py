import sys, json
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
import numpy as np
st = parse_protein('agcdr_raw/extracted/generated_structures/generated_sample_1.pdb')
chains = {}
for key, r in st.items():
    ch, rs = key[0], key[1]
    chains.setdefault(ch, {})[rs] = r
ag = chains['C']
ag_seq = ''.join(THREE2ONE[ag[k]['resn']] for k in sorted(ag))
study = 'FTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA'
print('ag chain C:', len(ag_seq), 'matches study antigen:', ag_seq == study)
print('resseq range:', min(ag), '-', max(ag))
# interface residues
def iface(ant, ab_dicts, cutoff=5.0):
    A=[(rs,np.array(x)) for rs,r in ant.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for rd in ab_dicts for r in rd.values() for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for rs,x in A:
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: out.add(rs); break
    return out
ifc = iface(ag, [chains['A'], chains['B']])
print('interface resSeq on chain C:', sorted(ifc))
# map resseq -> sequence position
pos = {k: i+1 for i, k in enumerate(sorted(ag))}
print('as sequence positions:', sorted(pos[r] for r in ifc))
EPI = {35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,94,95,96,97,98,99,100,105,106,107,108}
print('overlap with epitope:', sorted({pos[r] for r in ifc} & EPI))
