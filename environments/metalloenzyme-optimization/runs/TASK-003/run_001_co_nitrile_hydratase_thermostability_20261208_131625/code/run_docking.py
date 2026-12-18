import json
from vina import Vina
import os
run=os.environ.get('RUN') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
box=json.load(open(run+'/inputs/processed/docking_box.json'))
c=box['center']; s=box['size_angstrom']
v=Vina(sf_name='vina', seed=42, verbosity=1)
v.set_receptor(run+'/docking/receptor.pdbqt')
v.set_ligand_from_file(run+'/docking/ligand.pdbqt')
v.compute_vina_maps(center=c, box_size=s)
v.dock(exhaustiveness=8, n_poses=9)
e=v.energies()
print('energies:\n', e)
out={'receptor':'receptor.pdbqt (Co and modified Cys residues stripped; Vina cannot represent metal sites)',
     'ligand':'3-cyanopyridine (PubChem 3D SDF -> meeko PDBQT)',
     'box_center':c,'box_size':s,
     'score_kind':'Vina empirical scoring output (affinity_kcal_mol); NOT a binding free energy; no Kd inference',
     'energies':e}
json.dump(out, open(run+'/raw/vina_docking_parent.json','w'), indent=1, default=str)
print('ok')
