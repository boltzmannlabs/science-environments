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
from MDAnalysis.coordinates.XTC import XTCReader
with XTCReader(str(D/'uninterrupted/npt.xtc'),convert_units=False) as r:
 boxes=[r[i].triclinic_dimensions.copy().astype(float) for i in range(len(r)) if abs(r[i].time-2011.4)<1e-3]
assert len(boxes)==1;box=boxes[0]
def compare(a,b):
 x,l=a;y,m=b;d=x[:,:3]-y[:,:3];d-=np.rint(d@np.linalg.inv(box))@box
 return {'minimum_image_RMS_nm':float(np.sqrt(np.mean(np.sum(d*d,axis=1)))),'force_max_abs':float(np.max(abs(x[:,6:]-y[:,6:]))),'velocity_max_abs':float(np.max(abs(x[:,3:6]-y[:,3:6]))),'lambda_x_max_abs':float(np.max(abs(l[:,0]-m[:,0]))),'lambda_v_max_abs':float(np.max(abs(l[:,1]-m[:,1])))}
out={'at_seam_full_vs_segment':compare(F[1005700],M[1005700]),'at_seam_segment_vs_resumed':compare(M[1005700],T[1005700]),'box_note':'2011.4 ps XTC box, float32','production_gate_open':False}
(D/'seam_threeway.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
