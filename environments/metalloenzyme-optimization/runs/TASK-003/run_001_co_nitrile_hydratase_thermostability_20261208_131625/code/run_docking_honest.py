import json, os, sys
import numpy as np
from vina import Vina

run=os.getcwd(); proc=run+'/inputs/processed'
box=json.load(open(proc+'/docking_box.json')); c=box['center']; s=box['size_angstrom']

LIGAND=run+'/docking/ligand.pdbqt'

def dock(receptor_pdbqt, label, seed=42):
    v=Vina(sf_name='vina', seed=seed, verbosity=0)
    v.set_receptor(receptor_pdbqt)
    v.set_ligand_from_file(LIGAND)
    v.compute_vina_maps(center=c, box_size=s)
    v.dock(exhaustiveness=8, n_poses=9)
    e=v.energies()
    affs=[float(row[0]) for row in e]
    return affs

print('=== parent ===')
parent_affs=dock('docking/receptor_parent_honest.pdbqt','parent')
print('parent best:', min(parent_affs), 'all:', [round(a,3) for a in parent_affs])

results={'parent_receptor':'docking/receptor_parent_honest.pdbqt',
         'parent_scores':parent_affs}

for sub in ['A_N48D','A_E67Q','A_E12Q','A_E11Q','A_S9T','A_D10N','A_E3Q']:
    tag=sub.replace('A_','')
    receptor=f'docking/receptor_{sub}_honest.pdbqt'
    if not os.path.exists(receptor):
        print(sub,'MISSING receptor'); results[sub]=None; continue
    try:
        affs=dock(receptor,tag)
        print(sub,'best:',min(affs),'all:',[round(a,3) for a in affs])
        results[sub]={'best_affinity_kcal_mol':min(affs),'all_affinities':affs,
                      'delta_vs_parent':round(min(affs)-min(parent_affs),3),
                      'receptor':receptor}
    except Exception as e:
        print(sub,'FAILED:',e)
        results[sub]={'failed':str(e)}

json.dump(results, open(run+'/raw/vina_docking_honest.json','w'), indent=1)
print('saved raw/vina_docking_honest.json')
