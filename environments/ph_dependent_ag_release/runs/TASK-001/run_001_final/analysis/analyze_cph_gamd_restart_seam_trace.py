"""Trace actual molecular forces, coordinates and CpH state at one restart seam."""
from pathlib import Path
import csv,hashlib,json,os,shutil,subprocess,sys
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_seam_state_trace';S=R/'software_validation/cph_gamd_live_probe/pH6.0'
source_names=['npt'+s for s in ['.log','.edr','.xtc','.cpt','.gro']]+['live.tpr','cph-gamd-fixed-test.in']
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
hashes={n:sha(S/n) for n in source_names}
def parse(path):
 out={};record=None;atoms=[];lam=[]
 with path.open() as f:
  for line in f:
   x=line.split()
   if x[0]=='STEP':
    if record is not None:out[record]=np.array(atoms),np.array(lam)
    record=int(x[1]);atoms=[];lam=[]
   elif x[0]=='A':atoms.append([float(z) for z in x[2:]])
   elif x[0]=='L':lam.append([float(z) for z in x[2:]])
  if record is not None:out[record]=np.array(atoms),np.array(lam)
 return out
F=parse(D/'uninterrupted/restart-seam-full.txt');M=parse(D/'split/restart-seam-segment.txt');T=parse(D/'split/restart-seam-resume.txt')
comparisons={}
for step in sorted(F.keys() & T.keys()):
 a,l=F[step];b,m=T[step];assert a.shape==b.shape==(84956,9) and l.shape==m.shape==(82,2)
 comparisons[str(step)]={'atom_xyz_max_abs_nm':float(np.max(abs(a[:,:3]-b[:,:3]))),'atom_velocity_max_abs_nm_ps':float(np.max(abs(a[:,3:6]-b[:,3:6]))),'atom_force_max_abs_kJ_mol_nm':float(np.max(abs(a[:,6:]-b[:,6:]))),'lambda_position_max_abs':float(np.max(abs(l[:,0]-m[:,0]))),'lambda_velocity_max_abs_per_ps':float(np.max(abs(l[:,1]-m[:,1])))}
assert '1005700' in comparisons and '1005701' in comparisons
out={'scope':'pH 6.0 bounded diagnostic; comparison is raw state before trajectory writing, not a production qualification','source_hashes_at_analysis':hashes,'input_hashes':hashes,'full_and_segment_pre_restart_match':all(np.array_equal(F[s][0],M[s][0]) and np.array_equal(F[s][1],M[s][1]) for s in F.keys() & M.keys()),'comparisons':comparisons,'production_gate_open':False}
(D/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
