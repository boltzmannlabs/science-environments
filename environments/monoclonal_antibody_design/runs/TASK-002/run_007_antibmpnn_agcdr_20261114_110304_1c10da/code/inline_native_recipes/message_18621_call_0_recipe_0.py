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
for f in sorted(glob.glob('agcdr_raw/extracted/generated_structures/generated_sample_*.pdb'),
                key=lambda x: int(x.split('_')[-1].split('.')[0])):
    st=parse_protein(f)
    chains={}
    for key,r in st.items():
        ch, rs = key[0], key[1]
        chains.setdefault(ch,{})[rs]=r
    ag_ch = next((c for c,v in chains.items() if len(v) in range(110,120)), None)
    if ag_ch is None:
        print(f, 'no antigen chain', {c: len(v) for c,v in chains.items()}); continue
    ab_atoms = {c:v for c,v in chains.items() if c != ag_ch}
    ifc=set()
    for c, rdict in ab_atoms.items():
        ifc |= iface(chains[ag_ch], rdict)
    epi=sorted(ifc & EPI); hs=sorted(ifc & set(HS))
    rows.append(dict(sample=f.split('/')[-1], n_iface=len(ifc), epi_hits=len(epi),
                     hotspots=hs, chains={c: len(v) for c,v in chains.items()}))
    print(f"{rows[-1]['sample']}: iface {len(ifc)}, epitope {len(epi)}/28, hotspots {hs}")
json.dump(rows, open('agcdr_structure_scores.json','w'), indent=1)
print('chains example:', rows[0]['chains'] if rows else None)
