"""Trace actual molecular forces, coordinates and CpH state at one restart seam."""
from pathlib import Path
import csv,hashlib,json,os,shutil,subprocess,sys
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_seam_state_trace';assert not D.exists();D.mkdir();S=R/'software_validation/cph_gamd_live_probe/pH6.0';G=R/'tooling/gromacs_cph_restart_diagnostic_install/bin/gmx';LIB=R/'tooling/experimental_cph_gamd_live/libcph_gamd_fixed_test.so'
source_names=['npt'+s for s in ['.log','.edr','.xtc','.cpt','.gro']]+['live.tpr','cph-gamd-fixed-test.in']
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
hashes={n:sha(S/n) for n in source_names}
for name in ['uninterrupted','split']:
 W=D/name;W.mkdir()
 for n in source_names:shutil.copy2(S/n,W/n)
 shutil.copy2(R/'software_validation/cph_gamd_restart_deterministic/pH6.0/uninterrupted/full.tpr',W/'full.tpr')
assert sha(D/'uninterrupted/full.tpr')==sha(D/'split/full.tpr')
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',LD_PRELOAD=str(LIB),SCI_CPH_GAMD_FIXED_TEST='1',LD_LIBRARY_PATH=str(R/'tooling/gromacs_cph_restart_diagnostic_install/lib')+os.pathsep+os.environ.get('LD_LIBRARY_PATH',''))
def run(branch,label,extra=()):
 W=D/branch;E=env.copy();E['SCI_RESTART_TRACE_LABEL']=label
 args=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(W/(label+'.stdout.log')),'--seconds','900','--',str(G),'mdrun','-s','full.tpr','-deffnm','npt','-cpi','npt.cpt','-append','-cpt','.1','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme',*extra]
 with (W/(label+'.supervisor.log')).open('w') as f:p=subprocess.run(args,cwd=W,env=E,stdout=f,stderr=subprocess.STDOUT)
 assert p.returncode==0,(label,p.returncode)
 shutil.copy2(W/'cph-gamd-fixed-evaluations.csv',W/(label+'.bias.csv'))
run('uninterrupted','full');run('split','segment',['-nsteps','200']);run('split','resume')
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
out={'scope':'pH 6.0 bounded diagnostic; comparison is raw state before trajectory writing, not a production qualification','source_hashes_unchanged':all(sha(S/n)==h for n,h in hashes.items()),'input_hashes':hashes,'full_and_segment_pre_restart_match':all(np.array_equal(F[s][0],M[s][0]) and np.array_equal(F[s][1],M[s][1]) for s in F.keys() & M.keys()),'comparisons':comparisons,'production_gate_open':False}
(D/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
