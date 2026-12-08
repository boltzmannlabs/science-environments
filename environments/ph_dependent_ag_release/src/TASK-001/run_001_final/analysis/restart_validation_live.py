"""Repeat failed bounded restart qualification after relocation, on copied states.
No tolerance changes, no adaptive training, no production.
"""
from pathlib import Path
import csv,datetime,hashlib,json,os,shutil,subprocess
import numpy as np
from MDAnalysis.coordinates.XTC import XTCReader
B=Path('.')
S=B/'src/TASK-001/run_001_final'
R=B/'runs/TASK-001/run_001_final/restart_validation_live_20261203'
Q=B/'runs/TASK-001/run_001_final/software_validation/cph_gamd_live_probe'
R.mkdir(exist_ok=True)
G=S/'tooling/gromacs_cph_live_install/bin/gmx';L=S/'tooling/experimental_cph_gamd_live/libcph_gamd_fixed_test.so'
E=os.environ.copy();E.pop('PYTHONPATH',None);E.update(PYTHONNOUSERSITE='1',LD_LIBRARY_PATH=str(G.parent.parent/'lib')+':<python-env>/lib',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
TOL={'bias_identity_kJ_mol':1e-8,'seam_torsion_energy_kJ_mol':.05,'seam_bias_kJ_mol':.02,'lambda_export_abs':.001,'coordinate_minimum_image_RMS_nm':.002,'coordinate_minimum_image_max_nm':.01,'box_element_max_difference_nm':.001}
policy={'scope':'One-ps active-CpH/fixed-test-GaMD numerical restart comparison after relocation; no production or ensemble correctness claim','source':'copies of previously verified 1 ps live-probe checkpoints at 2011 ps, identical source hashes to original failing restart tests; no prior failed-branch checkpoints','duration_ps':1.0,'split_ps':.4,'tolerances':TOL,'settings':'same canonical TPR, single thread, -reprod -notunepme; -noappend native part files to avoid copying old 1.6 GB trajectories','production_gate_open':False,'source_preservation':'SHA-256 before/after; no source writes'}
(R/'policy.json').write_text(json.dumps(policy,indent=2)+'\n')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def run(W,label,args,bias=False):
 receipt=W/(label+'.execution.json')
 if receipt.exists():
  old=json.loads(receipt.read_text())
  assert old['returncode']==0 and old['command']==[str(G),*map(str,args)]
  return (W/(label+'.stdout.log')).read_text()
 env=E.copy()
 if bias:env.update(LD_PRELOAD=str(L),SCI_CPH_GAMD_FIXED_TEST='1')
 t=datetime.datetime.now(datetime.timezone.utc)
 p=subprocess.run([str(G),*map(str,args)],cwd=W,env=env,capture_output=True,text=True,timeout=600)
 (W/(label+'.stdout.log')).write_text(p.stdout);(W/(label+'.stderr.log')).write_text(p.stderr)
 rec={'command':[str(G),*map(str,args)],'returncode':p.returncode,'elapsed_s':(datetime.datetime.now(datetime.timezone.utc)-t).total_seconds()}
 (W/(label+'.execution.json')).write_text(json.dumps(rec,indent=2)+'\n')
 assert p.returncode==0,(label,p.returncode,p.stderr[-2000:])
 return p.stdout

def dynamics(W,label,checkpoint,extra=()):
 if (W/(label+'_bias.csv')).exists():
  assert json.loads((W/(label+'.execution.json')).read_text())['returncode']==0
  return list(csv.DictReader((W/(label+'_bias.csv')).open()))
 run(W,label,['mdrun','-s','full.tpr','-cpi',checkpoint,'-deffnm','test','-noappend','-cpt','.1','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme',*extra],True)
 rows=list(csv.DictReader((W/'cph-gamd-fixed-evaluations.csv').open()))
 shutil.copy2(W/'cph-gamd-fixed-evaluations.csv',W/(label+'_bias.csv'))
 return rows

def frames(W):
 out={}
 for p in sorted(W.glob('test.part*.xtc')):
  with XTCReader(str(p),convert_units=False) as reader:
   for ts in reader:
    out[round(float(ts.time),3)]=(ts.positions.copy().astype(float),ts.triclinic_dimensions.copy().astype(float))
 return out

def lambdas(W):
 allv={}
 for edr in sorted(W.glob('test.part*.edr')):
  prefix=edr.stem+'_lambda'
  run(W,prefix,['cphmd','-s','full.tpr','-e',edr.name,'-o',prefix,'-numplot','1'])
  arrays=[]
  for j in range(1,83):
   p=W/(prefix+'-coord-'+str(j)+'.xvg')
   a=np.array([[float(v) for v in line.split()] for line in p.read_text().splitlines() if line.strip() and not line.startswith(('#','@'))])
   arrays.append(a)
  assert all(np.array_equal(a[:,0],arrays[0][:,0]) for a in arrays)
  for i,t in enumerate(arrays[0][:,0]):allv[round(float(t),3)]=np.array([a[i,1] for a in arrays])
 return allv
results=[]
for ph in ['pH6.0','pH7.4']:
 C=R/ph;C.mkdir(exist_ok=True);source=Q/ph
 hashes={n:sha(source/n) for n in ['live.tpr','npt.cpt']}
 for branch in ['full','split']:
  W=C/branch;W.mkdir(exist_ok=True)
  for src,dest in [(source/'npt.cpt',W/'source.cpt'),(source/'live.tpr',W/'source.tpr'),(Q/ph/'cph-gamd-fixed-test.in',W/'cph-gamd-fixed-test.in')]:
   if dest.exists():assert sha(src)==sha(dest)
   else:shutil.copy2(src,dest)
  if branch=='full':run(W,'extend',['convert-tpr','-s','source.tpr','-extend','1','-o','full.tpr'])
  else:shutil.copy2(C/'full/full.tpr',W/'full.tpr')
 full=dynamics(C/'full','uninterrupted','source.cpt')
 first=dynamics(C/'split','first','source.cpt',['-nsteps','200'])
 second=dynamics(C/'split','second','test.cpt')
 canonical=first[:-1]+second
 steps=lambda a:[int(x['step']) for x in a]
 assert steps(full)==steps(canonical) and first[-1]['step']==second[0]['step']
 A=frames(C/'full');D=frames(C/'split');assert sorted(A)==sorted(D)
 rms=[];mx=[];box=[]
 for t in sorted(A):
  a,ba=A[t];d,bd=D[t];delta=a-d;delta-=np.rint(delta@np.linalg.inv(ba))@ba
  norms=np.linalg.norm(delta,axis=1);rms.append(float(np.sqrt(np.mean(norms**2))));mx.append(float(norms.max()));box.append(float(np.abs(ba-bd).max()))
 X=lambdas(C/'full');Y=lambdas(C/'split');assert sorted(X)==sorted(Y)
 lmax=max(float(np.abs(X[t]-Y[t]).max()) for t in X)
 def part_lambda(W,part):
  arr=[]
  for j in range(1,83):
   p=W/(part+'_lambda-coord-'+str(j)+'.xvg')
   arr.append(np.array([[float(v) for v in line.split()] for line in p.read_text().splitlines() if line.strip() and not line.startswith(('#','@'))]))
  return {round(float(t),3):np.array([a[i,1] for a in arr]) for i,t in enumerate(arr[0][:,0])}
 split_parts=sorted((C/'split').glob('test.part*.edr'));assert len(split_parts)==2
 first_l=part_lambda(C/'split',split_parts[0].stem);second_l=part_lambda(C/'split',split_parts[1].stem)
 prefix_l=max(float(np.abs(X[t]-first_l[t]).max()) for t in first_l)
 seam_t=max(first_l);seam_l=float(np.abs(first_l[seam_t]-second_l[seam_t]).max())
 seam_u=abs(float(first[-1]['torsion_energy_kJ_mol'])-float(second[0]['torsion_energy_kJ_mol']))
 seam_b=abs(float(first[-1]['boost_kJ_mol'])-float(second[0]['boost_kJ_mol']))
 par=(C/'full/cph-gamd-fixed-test.in').read_text().split();threshold,spring=float(par[1]),float(par[2])
 bias_error=max(abs(float(x['boost_kJ_mol'])-.5*spring*max(0,threshold-float(x['torsion_energy_kJ_mol']))**2) for x in full+canonical)
 prefix=max(abs(float(a['torsion_energy_kJ_mol'])-float(d['torsion_energy_kJ_mol'])) for a,d in zip(full,first))
 gates={'pre_split_lambda_control':prefix_l<=TOL['lambda_export_abs'],'seam_lambda_continuity':seam_l<=TOL['lambda_export_abs'],'pre_split_torsion_control':prefix<=TOL['seam_torsion_energy_kJ_mol'],'step_record_completeness':len(full)==501 and len(canonical)==501,'native_step_time_identity':all(abs(float(x['time_ps'])-.002*int(x['step']))<1e-7 for x in full+canonical),'seam_torsion_continuity':seam_u<=TOL['seam_torsion_energy_kJ_mol'],'seam_bias_continuity':seam_b<=TOL['seam_bias_kJ_mol'],'lambda_trajectory_reproduction':lmax<=TOL['lambda_export_abs'],'coordinate_RMS_reproduction':max(rms)<=TOL['coordinate_minimum_image_RMS_nm'],'coordinate_max_reproduction':max(mx)<=TOL['coordinate_minimum_image_max_nm'],'box_reproduction':max(box)<=TOL['box_element_max_difference_nm'],'bias_identity':bias_error<=TOL['bias_identity_kJ_mol'],'source_inputs_unchanged':all(sha(source/n)==h for n,h in hashes.items())}
 rec={'pH':float(ph[2:]),'source_hashes':hashes,'TPR_sha256':sha(C/'full/full.tpr'),'first_step':int(full[0]['step']),'last_step':int(full[-1]['step']),'seam_step':int(second[0]['step']),'full_bias_records':len(full),'canonical_bias_records':len(canonical),'pre_split_torsion_max_difference_kJ_mol':prefix,'seam_torsion_difference_kJ_mol':seam_u,'seam_bias_difference_kJ_mol':seam_b,'pre_split_lambda_difference':prefix_l,'seam_lambda_difference':seam_l,'max_lambda_difference':lmax,'max_coordinate_RMS_nm':max(rms),'max_coordinate_difference_nm':max(mx),'max_box_element_difference_nm':max(box),'bias_identity_error_kJ_mol':bias_error,'gates':gates,'all_declared_checks_met':all(gates.values()),'production_gate_open':False,'caveat':'Chaotic trajectory divergence is not by itself proof of incorrect equilibrium sampling. This is the existing numerical qualification test, not a newly imposed scientific objective.'}
 (C/'verification.json').write_text(json.dumps(rec,indent=2)+'\n');results.append(rec)
 (R/'verification.json').write_text(json.dumps({'policy':policy,'cases':results,'all_declared_checks_met':all(x['all_declared_checks_met'] for x in results),'production_gate_open':False},indent=2)+'\n')
 print(json.dumps(rec),flush=True)
