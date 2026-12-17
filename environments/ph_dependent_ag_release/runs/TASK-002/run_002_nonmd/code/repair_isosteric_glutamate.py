"""Repair Q->E new-oxygen placement using deposited isosteric correspondence.
Only modeled OE2 coordinates change, in separately saved copies. No dynamics.
"""
from pathlib import Path
import json,hashlib
import numpy as np
from openmm.app import PDBFile
from openmm import unit as u
B=Path('.');R=B/'runs/TASK-002/run_002_nonmd'
parent=PDBFile(str(R/'inputs/parent_Fab_observed.pdb'))
def get(p,chain,num):return {a.name:a for r in p.topology.residues() if r.chain.id==chain and r.id==str(num) for a in r.atoms()}
P=get(parent,'L',96);X=np.asarray(parent.positions.value_in_unit(u.angstrom));names=['CB','CG','CD','OE1']
for member in ['Q90E','Q90E_I93H']:
 d=R/'prepared_isosteric'/member;d.mkdir(parents=True,exist_ok=True);source=R/'prepared'/member/'capped_heavy.pdb'
 assert not (d/'capped_heavy.pdb').exists()
 p=PDBFile(str(source));A=get(p,'L',96);Y=np.asarray(p.positions.value_in_unit(u.angstrom))
 px=np.array([X[P[n].index] for n in names]);py=np.array([Y[A[n].index] for n in names]);mx=px.mean(0);my=py.mean(0)
 U,s,Vt=np.linalg.svd((px-mx).T@(py-my));D=np.eye(3);D[-1,-1]=np.linalg.det(U@Vt);rotation=U@D@Vt
 target=(X[P['NE2'].index]-mx)@rotation+my;old=Y[A['OE2'].index].copy();Y[A['OE2'].index]=target
 before={n:float(np.linalg.norm(old-Y[A[n].index])) for n in names};after={n:float(np.linalg.norm(target-Y[A[n].index])) for n in names}
 assert after['CG']>2 and after['CB']>2 and 1.1<after['CD']<1.6,after
 out=d/'capped_heavy.pdb'
 with out.open('w') as f:PDBFile.writeFile(p.topology,Y*u.angstrom,f,keepIds=True)
 record={'member':member,'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_parent':str(R/'inputs/parent_Fab_observed.pdb'),'change':'Only modeled L96 GLU OE2 position changed. Fit deposited parent GLN CB/CG/CD/OE1 to the variant local frame, then map deposited GLN NE2 to the isosteric GLU OE2. This is an explicit atom-reconstruction adaptation, not an inferred titration or affinity result.','local_common_atom_fit_RMSD_A':float(np.sqrt(np.mean(np.sum(((px-mx)@rotation+my-py)**2,axis=1)))),'old_OE2_A':old.tolist(),'new_OE2_A':target.tolist(),'old_distances_A':before,'new_distances_A':after,'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'new_MD_steps':0,'old_failed_models_and_minimizations_preserved':True}
 (d/'repair.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
