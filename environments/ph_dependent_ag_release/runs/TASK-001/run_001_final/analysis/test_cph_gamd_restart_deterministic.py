"""Compare uninterrupted and split active-CpH/fixed-GaMD trajectories.
Copies only; no adaptive training, production, or tolerance adjustment.
"""
from pathlib import Path
import csv,json,hashlib,os,shutil,subprocess,sys
import numpy as np
from MDAnalysis.coordinates.XTC import XTCReader
import run_matched_cph_equilibration as helper
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_restart_deterministic';D.mkdir(exist_ok=True);G=R/'tooling/gromacs_cph_live_install/bin/gmx';LIB=R/'tooling/experimental_cph_gamd_live/libcph_gamd_fixed_test.so'
assert not (D/'verification.json').exists(),'Completed validation must not be silently repeated'
helper.G=G;helper.E['OMP_NUM_THREADS']='1';helper.E['LD_LIBRARY_PATH']=str(R/'tooling/gromacs_cph_live_install/lib')+os.pathsep+os.environ.get('LD_LIBRARY_PATH','')
policy={'duration_ps':1.,'split_at_ps':.4,'pH':[6.,7.4],'mode':'Deterministic single-thread active CpH/fixed-GaMD restart, one canonical TPR, -reprod -notunepme','production_gate_open':False,'tolerances':{'bias_identity_kJ_mol':1e-8,'seam_torsion_energy_kJ_mol':.05,'seam_bias_kJ_mol':.02,'lambda_export_abs':.001,'coordinate_minimum_image_RMS_nm':.002,'coordinate_minimum_image_max_nm':.01,'box_element_max_difference_nm':.001},'seam_policy':'Validate duplicate seam, then retain the resumed segment row, matching native append semantics','scope':'Short numerical restart reproducibility, not production or statistical convergence'}
(D/'policy.json').write_text(json.dumps(policy,indent=2)+'\n');results=[]
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def csvrows(p):return list(csv.DictReader(p.open()))
def writecsv(p,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def dynamics(W,tpr,label,extra=()):
 env=helper.E.copy();env.update(LD_PRELOAD=str(LIB),SCI_CPH_GAMD_FIXED_TEST='1')
 args=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(W/(label+'.stdout.log')),'--seconds','900','--',str(G),'mdrun','-s',tpr,'-deffnm','npt','-cpi','npt.cpt','-append','-cpt','.1','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme']+list(extra)
 with (W/(label+'.supervisor.log')).open('w') as f:p=subprocess.run(args,cwd=W,env=env,stdout=f,stderr=subprocess.STDOUT)
 assert p.returncode==0,f'Native restart test failed: {W}, {label}'
 return csvrows(W/'cph-gamd-fixed-evaluations.csv')
def lambdas(W,tpr,label):
 helper.command(W,label,['cphmd','-s',tpr,'-e','npt.edr','-o',label,'-numplot','1'])
 arrays=[]
 for j in range(1,83):
  path=W/(label+'-coord-'+str(j)+'.xvg');values=np.array([[float(v) for v in line.split()] for line in path.read_text().splitlines() if line.strip() and not line.startswith(('#','@'))]);values=values[values[:,0]>=2011-1e-6];assert np.isfinite(values).all();arrays.append(values)
 assert all(np.array_equal(v[:,0],arrays[0][:,0]) for v in arrays)
 return arrays[0][:,0],np.array([v[:,1] for v in arrays]).T
def tailcoords(W):
 with XTCReader(str(W/'npt.xtc'),convert_units=False) as reader:
  # The requested tail has six frames at the inherited 0.2 ps cadence.
  out=[]
  for i in range(len(reader)-6,len(reader)):
   ts=reader[i];out.append((float(ts.time),ts.positions.copy().astype(float),ts.triclinic_dimensions.copy().astype(float)))
 return out
for ph in [6.,7.4]:
 S=R/'software_validation/cph_gamd_live_probe'/('pH'+str(ph));C=D/('pH'+str(ph));C.mkdir(exist_ok=True)
 source_files=['npt'+suffix for suffix in ['.log','.edr','.xtc','.cpt','.gro']]+['live.tpr','cph-gamd-fixed-test.in']
 initial_hashes={name:sha(S/name) for name in source_files}
 for branch in ['uninterrupted','split']:
  W=C/branch;W.mkdir(exist_ok=True)
  for name in source_files:shutil.copy2(S/name,W/name)
  if branch=='uninterrupted':helper.command(W,'extend_full',['convert-tpr','-s','live.tpr','-extend','1.0','-o','full.tpr'])
  else:shutil.copy2(C/'uninterrupted/full.tpr',W/'full.tpr')
 assert sha(C/'uninterrupted/full.tpr')==sha(C/'split/full.tpr')
 W=C/'uninterrupted';full=dynamics(W,'full.tpr','full_run');writecsv(W/'bias_full.csv',full)
 tf,Xf=lambdas(W,'full.tpr','full_lambda')
 W=C/'split'
 first=dynamics(W,'full.tpr','first_segment',extra=['-nsteps','200']);writecsv(W/'bias_first_segment.csv',first)
 tm,Xm=lambdas(W,'full.tpr','mid_lambda')
 second=dynamics(W,'full.tpr','second_segment');writecsv(W/'bias_second_segment.csv',second)
 ts,Xs=lambdas(W,'full.tpr','resumed_lambda')
 assert len(first)>0 and len(second)>0 and first[-1]['step']==second[0]['step'];seam=int(second[0]['step'])
 seam_ud=abs(float(first[-1]['torsion_energy_kJ_mol'])-float(second[0]['torsion_energy_kJ_mol']));seam_b=abs(float(first[-1]['boost_kJ_mol'])-float(second[0]['boost_kJ_mol']))
 canonical=first[:-1]+second;writecsv(W/'bias_canonical.csv',canonical)
 def steps(rows):return np.array([int(row['step']) for row in rows])
 expected=np.arange(int(full[0]['step']),int(full[-1]['step'])+1);complete=np.array_equal(steps(full),expected) and np.array_equal(steps(canonical),expected)
 assert np.array_equal(tf,ts);lambda_max=float(np.max(np.abs(Xf-Xs)));seam_index=int(np.argmin(abs(ts-tm[-1])));seam_lambda=float(np.max(np.abs(Xm[-1]-Xs[seam_index])))
 prefix_lambda=float(np.max(np.abs(Xf[:len(tm)]-Xm)));prefix_ud=float(np.max(np.abs(np.array([float(row['torsion_energy_kJ_mol']) for row in full[:len(first)]])-np.array([float(row['torsion_energy_kJ_mol']) for row in first]))))
 bparams=(S/'cph-gamd-fixed-test.in').read_text().split();threshold=float(bparams[1]);spring=float(bparams[2]);identity_error=0.
 for row in full+canonical:
  gap=max(0.,threshold-float(row['torsion_energy_kJ_mol']));identity_error=max(identity_error,abs(float(row['boost_kJ_mol'])-.5*spring*gap*gap))
 A=tailcoords(C/'uninterrupted');B=tailcoords(C/'split');coordinate_rms=[];coordinate_max=[];box_error=[]
 for (ta,a,boxa),(tb,b,boxb) in zip(A,B):
  assert abs(ta-tb)<1e-4;delta=a-b;fractional=delta@np.linalg.inv(boxa);delta-=np.rint(fractional)@boxa;coordinate_rms.append(float(np.sqrt(np.mean(np.sum(delta*delta,axis=1)))));coordinate_max.append(float(np.sqrt(np.sum(delta*delta,axis=1)).max()));box_error.append(float(np.abs(boxa-boxb).max()))
 tol=policy['tolerances'];gates={'pre_split_lambda_control':prefix_lambda<=tol['lambda_export_abs'],'pre_split_torsion_control':prefix_ud<=tol['seam_torsion_energy_kJ_mol'],'native_step_time_identity':all(abs(float(row['time_ps'])-.002*int(row['step']))<1e-7 for row in full+canonical),'step_record_completeness':bool(complete),'seam_torsion_continuity':seam_ud<=tol['seam_torsion_energy_kJ_mol'],'seam_bias_continuity':seam_b<=tol['seam_bias_kJ_mol'],'seam_lambda_continuity':seam_lambda<=tol['lambda_export_abs'],'lambda_trajectory_reproduction':lambda_max<=tol['lambda_export_abs'],'coordinate_RMS_reproduction':max(coordinate_rms)<=tol['coordinate_minimum_image_RMS_nm'],'coordinate_max_reproduction':max(coordinate_max)<=tol['coordinate_minimum_image_max_nm'],'box_reproduction':max(box_error)<=tol['box_element_max_difference_nm'],'bias_identity':identity_error<=tol['bias_identity_kJ_mol'],'source_inputs_unchanged':all(sha(S/n)==h for n,h in initial_hashes.items())}
 result={'pH':ph,'pre_split_lambda_difference':prefix_lambda,'pre_split_torsion_energy_difference_kJ_mol':prefix_ud,'TPR_sha256':sha(W/'full.tpr'),'source_file_sha256':initial_hashes,'seam_step':seam,'canonical_bias_rows':len(canonical),'seam_energy_difference_kJ_mol':seam_ud,'seam_bias_difference_kJ_mol':seam_b,'seam_lambda_difference':seam_lambda,'max_lambda_trajectory_difference':lambda_max,'max_coordinate_RMS_nm':max(coordinate_rms),'max_coordinate_difference_nm':max(coordinate_max),'max_box_difference_nm':max(box_error),'bias_identity_error_kJ_mol':identity_error,'gates':gates,'all_declared_restart_checks_met':all(gates.values()),'production_gate_open':False}
 (C/'verification.json').write_text(json.dumps(result,indent=2)+'\n');results.append(result);print(json.dumps(result),flush=True)
 # Preserve both pH results even if one fails; never promote a failed restart.
(D/'verification.json').write_text(json.dumps({'scope':policy['scope'],'cases':results,'all_declared_restart_checks_met':all(x['all_declared_restart_checks_met'] for x in results),'production_gate_open':False},indent=2)+'\n')
assert all(x['all_declared_restart_checks_met'] for x in results),'Restart reproducibility did not meet the declared criteria'
