"""Examine the measured seam difference and precision of periodic representation."""
from pathlib import Path
import hashlib,json
import numpy as np
from MDAnalysis.coordinates.XTC import XTCReader
R=Path(__file__).resolve().parents[1];S=R/'software_validation/cph_gamd_seam_state_trace';C=R/'software_validation/cph_gamd_restart_force_components_virial_corrected';D=R/'software_validation/cph_gamd_wrap_precision_audit';assert not D.exists();D.mkdir()
def read(path):
 atoms=[];lambdas=[];active=False
 with path.open() as f:
  for line in f:
   q=line.split()
   if q[0]=='STEP':
    if active:break
    active=int(q[1])==1005700
   elif active and q[0]=='A':atoms.append([float(x) for x in q[2:]])
   elif active and q[0]=='L':lambdas.append([float(x) for x in q[2:]])
 return np.array(atoms),np.array(lambdas)
a,la=read(S/'uninterrupted/restart-seam-full.txt');b,lb=read(S/'split/restart-seam-resume.txt');assert a.shape==b.shape==(84956,9) and np.array_equal(la,lb)
with XTCReader(str(S/'uninterrupted/npt.xtc'),convert_units=False) as reader:
 matches=[reader[i].triclinic_dimensions.copy().astype(float) for i in range(len(reader)) if abs(reader[i].time-2011.4)<1e-3]
assert len(matches)==1;box=matches[0];raw=a[:,:3]-b[:,:3];N=np.rint(raw@np.linalg.inv(box));residual=raw-N@box;norm=np.linalg.norm(residual,axis=1);force=np.linalg.norm(a[:,6:]-b[:,6:],axis=1);shifted=np.any(N!=0,axis=1)
def quant(x):return {str(p):float(np.percentile(x,p)) for p in [0,50,90,99,100]}
rows=[]
for component in ['after_short_range_nonbonded','after_listed_and_bias','virial_buffer_after_long_range','bias_correction']:
 fa=np.loadtxt(C/'uninterrupted'/('component-full-'+component+'.txt'))[:,1:];fb=np.loadtxt(C/'split'/('component-resume-'+component+'.txt'))[:,1:];dd=np.linalg.norm(fa-fb,axis=1);rows.append({'buffer':component,'shifted_RMS':float(np.sqrt(np.mean(dd[shifted]**2))),'unshifted_RMS':float(np.sqrt(np.mean(dd[~shifted]**2))),'shifted_max':float(dd[shifted].max()),'unshifted_max':float(dd[~shifted].max())})
out={'scope':'Analysis of saved native float32 seam states; not a new force calculation, not proof of causation','pH':6.0,'atoms':len(a),'shifted_atom_count':int(shifted.sum()),'box_used':'seam XTC box, single-precision serialized','minimum_image_residual_norm_nm_percentiles':quant(norm),'force_difference_norm_kJ_mol_nm_percentiles':quant(force),'shifted_position_residual_nm_percentiles':quant(norm[shifted]),'unshifted_position_residual_nm_percentiles':quant(norm[~shifted]),'shifted_force_difference_kJ_mol_nm_percentiles':quant(force[shifted]),'unshifted_force_difference_kJ_mol_nm_percentiles':quant(force[~shifted]),'component_buffers':rows,'lambdas_exactly_equal':bool(np.array_equal(la,lb)),'velocities_exactly_equal':bool(np.array_equal(a[:,3:6],b[:,3:6])),'production_gate_open':False}
(D/'verification.json').write_text(json.dumps(out,indent=2)+'\n');np.savez_compressed(D/'coordinate_fixtures_native_float_values.npz',full=a[:,:3],resumed=b[:,:3],box=box,lambda_position=la[:,0],lambda_velocity=la[:,1]);print(json.dumps(out,indent=2))
