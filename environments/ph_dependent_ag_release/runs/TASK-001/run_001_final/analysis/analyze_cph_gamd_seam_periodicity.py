"""Analyze saved seam traces modulo actual periodic cell; never run dynamics."""
from pathlib import Path
import json,hashlib
import numpy as np
from MDAnalysis.coordinates.XTC import XTCReader
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_seam_state_trace'
def read(path,target):
 atoms=[];lam=[];active=False
 with path.open() as f:
  for line in f:
   v=line.split()
   if v[0]=='STEP':
    if active:break
    active=int(v[1])==target
   elif active and v[0]=='A':atoms.append([float(z) for z in v[2:]])
   elif active and v[0]=='L':lam.append([float(z) for z in v[2:]])
 return np.asarray(atoms),np.asarray(lam)
with XTCReader(str(D/'uninterrupted/npt.xtc'),convert_units=False) as r:
 matches=[r[i].triclinic_dimensions.copy().astype(float) for i in range(len(r)) if abs(r[i].time-2011.4)<1e-3]
assert len(matches)==1;box=matches[0];records={}
for step in [1005700,1005701,1005702]:
 a,l=read(D/'uninterrupted/restart-seam-full.txt',step);b,m=read(D/'split/restart-seam-resume.txt',step);assert a.shape==b.shape==(84956,9)
 d=a[:,:3]-b[:,:3];frac=d@np.linalg.inv(box);n=np.rint(frac);pbc=d-n@box;norm=np.linalg.norm(pbc,axis=1);force=np.linalg.norm(a[:,6:]-b[:,6:],axis=1)
 records[str(step)]={'coordinate_minimum_image_rms_nm':float(np.sqrt(np.mean(norm**2))),'coordinate_minimum_image_max_nm':float(max(norm)),'raw_max_component_nm':float(np.max(abs(d))),'nonzero_lattice_shift_atoms':int(np.sum(np.any(n!=0,axis=1))),'max_absolute_lattice_shift':float(np.max(abs(n))),'force_difference_rms_kJ_mol_nm':float(np.sqrt(np.mean(force**2))),'force_difference_max_kJ_mol_nm':float(force.max()),'velocity_difference_max_nm_ps':float(np.max(abs(a[:,3:6]-b[:,3:6]))),'lambda_position_max_abs':float(np.max(abs(l[:,0]-m[:,0]))),'lambda_velocity_max_abs':float(np.max(abs(l[:,1]-m[:,1])))}
out={'method':'Nearest fractional lattice-vector subtraction using the 2011.4 ps XTC box for seam and two subsequent steps; box compressed to float32 and changes slightly during NPT','pH':6.0,'steps':records,'production_gate_open':False}
(D/'periodic_comparison.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
