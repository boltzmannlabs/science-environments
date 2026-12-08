#!/usr/bin/env python3
"""Materialize complete classical systems; preserves imported solute geometry."""
from pathlib import Path
import json,subprocess,time,resource,hashlib
import numpy as np
import parmed as pmd
from parmed.tools.actions import HMassRepartition
B=Path('<ENV_ROOT>')
PRIOR=B/'results/task_006/continuation_20261203T113918Z'
R=B/'results/task_006/execution_v2_20261204T041519Z'
S=B/'inputs/task_006'
LIB=B/'runs/task_006/launch_20261203T105619Z/retrieved_inputs/EVB_Simulations/1_Amber_minimization/1_minimization/SUB.lib'
FRC=B/'runs/task_006/launch_20261203T105619Z/retrieved_inputs/Classical_MD_Simulations/Parameter_SUB/SUB.frcmod'
R.mkdir(parents=True,exist_ok=True)
receipts=[]
for name in ['Des27_liganded','Des27_unliganded','Des27.7_liganded','Des27.7_unliganded']:
 d=R/'classical'/name/'solvation_v2';d.mkdir(parents=True,exist_ok=True)
 if (d/'preparation_receipt.json').exists():
  receipts.append(json.loads((d/'preparation_receipt.json').read_text()));continue
 dry=pmd.load_file(str(PRIOR/'classical_preparation'/name/'dry.prmtop'))
 charge=sum(a.charge for a in dry.atoms);chlorides=round(24+charge);assert chlorides in (12,13)
 text='source leaprc.protein.ff19SB\nsource leaprc.gaff2\nsource leaprc.water.opc\n'
 if name.endswith('_liganded'):text+=f'loadoff {LIB}\nloadamberparams {FRC}\n'
 text+=f'mol = loadpdb {S/(name+".pdb")}\nsolvateOct mol OPCBOX 11.0\naddIonsRand mol MG 12 CL {chlorides}\ncheck mol\ncharge mol\nsaveamberparm mol system.prmtop system.inpcrd\nsavepdb mol system.pdb\nquit\n'
 reused=(d/'system.prmtop').exists()
 if not reused:
  (d/'prepare.leap').write_text(text)
 else: assert (d/'prepare.leap').read_text()==text,'Existing preparation has different inputs'
 t=time.monotonic();u=resource.getrusage(resource.RUSAGE_CHILDREN)
 if not reused:
  with (d/'tleap.log').open('w') as f:
   p=subprocess.run(['<HOME>/anaconda3/bin/tleap','-s','-f','prepare.leap'],cwd=d,stdout=f,stderr=subprocess.STDOUT,timeout=90)
  assert p.returncode==0
 v=resource.getrusage(resource.RUSAGE_CHILDREN)
 assert (d/'system.prmtop').is_file()
 top=pmd.load_file(str(d/'system.prmtop'),xyz=str(d/'system.inpcrd'))
 original=pmd.load_file(str(PRIOR/'classical_preparation'/name/'dry.prmtop'),xyz=str(PRIOR/'classical_preparation'/name/'dry.inpcrd'))
 n=len(original.atoms);assert [a.name for a in top.atoms[:n]]==[a.name for a in original.atoms]
 assert [a.residue.name for a in top.atoms[:n]]==[a.residue.name for a in original.atoms]
 x=original.coordinates;y=top.coordinates[:n]
 xc=x-x.mean(axis=0);yc=y-y.mean(axis=0)
 uu,ss,vv=np.linalg.svd(xc.T@yc);rotation=uu@vv
 assert np.linalg.det(rotation)>0.999999,'Improper solute transform'
 translation=y.mean(axis=0)-x.mean(axis=0)@rotation
 max_residual=float(np.abs(x@rotation+translation-y).max());assert max_residual<1e-5
 q=sum(a.charge for a in top.atoms);assert abs(q)<1e-4
 mass_before=sum(a.mass for a in top.atoms)
 HMassRepartition(top,'3.024').execute()
 assert abs(sum(a.mass for a in top.atoms)-mass_before)<1e-6
 assert all(abs(a.mass-3.024)<1e-5 for a in top.atoms[:n] if a.atomic_number==1)
 top.save(str(d/'system_hmr.prmtop'),overwrite=False)
 lastres=257 if name.endswith('_liganded') else 256
 (d/'minimize.in').write_text(f'CPU solvent minimization with all solute restrained\n&cntrl\n imin=1, maxcyc=1000, ncyc=100, ntx=1,\n ntpr=50, ntwr=500, ntc=2, ntf=2, ntb=1, ntp=0, cut=8.0,\n ntr=1, restraintmask=\":1-{lastres}\", restraint_wt=100.0,\n ioutfm=1, ntxo=2,\n/\n')
 h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 rec={'system':name,'source_sha256':h(S/(name+'.pdb')),'status':'prepared_not_equilibrated','atom_count':len(top.atoms),'solute_atoms':n,'waters':sum(r.name=='WAT' for r in top.residues),'Mg_count':12,'Cl_count':chlorides,'neutral_charge_e':q,'original_solute_rotation':rotation.tolist(),'original_solute_translation_angstrom':translation.tolist(),'max_geometry_residual_after_rigid_transform_angstrom':max_residual,'HMR_hydrogen_mass_Da':3.024,'mass_conserved':True,'water_HMR':False,'LEaP_CPU_seconds':None if reused else v.ru_utime+v.ru_stime-u.ru_utime-u.ru_stime,'reused_existing_LEaP_outputs':reused,'LEaP_wall_seconds':time.monotonic()-t,'files':{p.name:h(p) for p in d.iterdir() if p.is_file()},'ion_resolution':'Bound uses published 12 Mg2+/12 Cl-. Unbound ASH162 adds +1 solute charge, requiring 13 Cl- for electroneutrality; this is a declared preparation adjustment, not exact reproduction of ambiguous published count.'}
 (d/'preparation_receipt.json').write_text(json.dumps(rec,indent=2)+'\n');receipts.append(rec)
 (R/'classical_preparation.json').write_text(json.dumps(receipts,indent=2)+'\n')
 print(json.dumps({k:rec[k] for k in ['system','atom_count','waters','Cl_count','neutral_charge_e','mass_conserved','max_geometry_residual_after_rigid_transform_angstrom']}),flush=True)
