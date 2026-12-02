import sys, json, glob
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
import numpy as np
EPI = {35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,94,95,96,97,98,99,100,105,106,107,108}
HS = [37,39,41,96,98]
def iface(ant, ab, cutoff=5.0):
    A=[(rs,np.array(x)) for rs,r in ant.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for r in ab.values() for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for rs,x in A:
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: out.add(rs); break
    return out
rows=[]
for f in sorted(glob.glob('rfab_raw/extracted/ab_des_output_*_dldesign_*.pdb')):
    st=parse_protein(f)
    chains={}
    for key,r in st.items():
        ch, rs = key[0], key[1]
        chains.setdefault(ch,{})[rs]=r
    if 'H' not in chains or 'T' not in chains: continue
    ifc=iface(chains['T'], chains['H'])
    epi=sorted(ifc & EPI); hs=sorted(ifc & set(HS))
    hseq=''.join(THREE2ONE[chains['H'][k]['resn']] for k in sorted(chains['H']))
    rows.append(dict(file=f.split('/')[-1], n_iface=len(ifc), epi_hits=len(epi), hotspots=hs,
                     H3=hseq[96:109] if len(hseq)>=109 else hseq[-13:]))
    print(f"{f.split('/')[-1]}: iface {len(ifc)}, epitope {len(epi)}/28, hotspots {hs}, H3={rows[-1]['H3']}")
json.dump(rows, open('rfab_structure_scores.json','w'), indent=1)
print(len(rows), 'scored')
