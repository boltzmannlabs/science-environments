"""Construct two serialized seam configurations with frozen recorded lambda state.
Input values come from diagnostic native float traces; no checkpoint conversion.
"""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys
import numpy as np
import run_matched_cph_equilibration as helper
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_wrap_precision_audit';S=R/'equilibration/matched_cph_1ns/pH6.0';A=np.load(D/'coordinate_fixtures_native_float_values.npz');box=A['box'];lam=A['lambda_position'];assert len(lam)==82
for label in ['full','resumed']:
 x=A[label];path=D/(label+'.gro')
 with path.open('w') as f:
  f.write('Frozen seam fixture '+label+'; no dynamics\n'+str(len(x))+'\n')
  for i,(a,b,c) in enumerate(x):f.write(f'{1:5d}{"FIX":<5}{"X":>5}{(i+1)%100000:5d}{a:15.9f}{b:15.9f}{c:15.9f}\n')
  f.write(' '.join(format(z,'.17g') for z in [box[0,0],box[1,1],box[2,2],box[0,1],box[0,2],box[1,0],box[1,2],box[2,0],box[2,1]])+'\n')
for n in ['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','phneutral.pdb','index.ndx']:shutil.copy2(S/n,D/n)
shutil.copytree(S/'charmm36-mar2019-cphmd.ff',D/'charmm36-mar2019-cphmd.ff');text=(S/'npt.mdp').read_text();settings={'nsteps':0,'init-step':0,'tinit':0,'pcoupl':'no','refcoord-scaling':'no','continuation':'yes','gen-vel':'no','nstcalcenergy':1,'nstenergy':1,'nstlog':1,'nstxout':1,'nstvout':0,'nstfout':1,'nstxout-compressed':0,'lambda-dynamics-calibration':'yes'};i=0
for line in text.splitlines():
 m=re.match(r'(lambda-dynamics-atom-set\d+-initial-lambda)\s*=\s*([^;]+)',line.strip())
 if m:
  n=len(m.group(2).split());settings[m.group(1)]=' '.join(format(x,'.17g') for x in lam[i:i+n]);i+=n
assert i==82;text=helper.mdp_update(text,settings);(D/'frozen.mdp').write_text(text)
for precision in ['single','double']:
 G=R/('tooling/gromacs_cph_restart_diagnostic_install/bin/gmx' if precision=='single' else 'tooling/gromacs_cph_double_install/bin/gmx_d')
 env=helper.E.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
 args=[str(G),'grompp','-f','frozen.mdp','-c','full.gro','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o',precision+'.tpr'];p=subprocess.run(args,cwd=D,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180);(D/(precision+'_grompp.stdout.log')).write_text(p.stdout);print(precision,p.returncode,flush=True);assert p.returncode==0
(D/'fixtures.json').write_text(json.dumps({'source':'Native pH 6.0 checkpoint seam raw position/lambda traces; float32 coordinates written to 9-decimal-nm GRO','box':'Copied 2011.4 ps XTC cell, not native full-precision cell','lambda':'82 same recorded values; fixed using calibration mode, no dynamics','representations':['full','resumed'],'tpr':['single.tpr','double.tpr'],'production_gate_open':False},indent=2)+'\n')
