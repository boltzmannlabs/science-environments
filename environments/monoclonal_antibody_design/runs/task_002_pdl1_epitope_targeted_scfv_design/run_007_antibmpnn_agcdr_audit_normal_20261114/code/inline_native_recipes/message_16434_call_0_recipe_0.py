# generate epitope residue list: 5 hotspots + 4.5A neighbors on study antigen
import json, sys
sys.path.insert(0, 'src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein
import numpy as np
ag = parse_protein('src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/inputs/antigen_pdl1_Vdomain.pdb', 'A')
hotspots = [37, 39, 41, 96, 98]
hot_atoms = []
by_num = {r['resseq']: r for r in ag.values()}
for h in hotspots:
    for a in by_num[h]['atoms'].values():
        hot_atoms.append(np.array(a))
hot_atoms = np.array(hot_atoms)
epitope = set(hotspots)
for num, r in by_num.items():
    for a in r['atoms'].values():
        d = np.linalg.norm(hot_atoms - np.array(a), axis=1).min()
        if d <= 4.5:
            epitope.add(num); break
res = sorted(epitope)
print('epitope residues (study numbering, chain A):', res)
print(len(res))
json.dump([f'A:{n}' for n in res], open('/home/boltzmann10/.sci/cache/scratch/task002/epitope_residues.json','w'))
