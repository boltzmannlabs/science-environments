"""Exercise experimental fixed GaMD on one already-prepared W1 configuration.
Bounded 2-step conditional-force tests only, not production or active-CpH validation.
"""
from pathlib import Path
import csv,hashlib,json,os,re,shutil,subprocess,sys
import numpy as np
from MDAnalysis.coordinates.TRR import TRRReader
R=Path(__file__).resolve().parents[1];S=R/'equilibration/matched_cph_1ns/pH6.0';D=R/'software_validation/cph_gamd_fixed_probe_double';G=R/'tooling/gromacs_cph_double_install/bin/gmx_d';LIB=R/'tooling/experimental_cph_gamd_double/libcph_gamd_fixed_test.so';D.mkdir(exist_ok=True)
assert not (D/'verification.json').exists(),'Do not repeat a completed probe'
E=os.environ.copy();E.update(OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
for name in ['topol.top','topol_Protein_chain_L.itp','topol_Protein_chain_H.itp','posre_Protein_chain_L.itp','posre_Protein_chain_H.itp','phneutral.pdb','index.ndx']:shutil.copy2(S/name,D/name)
if not (D/'charmm36-mar2019-cphmd.ff').exists():shutil.copytree(S/'charmm36-mar2019-cphmd.ff',D/'charmm36-mar2019-cphmd.ff')
p=subprocess.run([str(R/'tooling/cph_edr_last'),str(S/'npt.edr')],capture_output=True,text=True,check=True);state=json.loads(p.stdout);assert abs(state['time_ps']-2010)<1e-5
text=(S/'npt.mdp').read_text();settings={'nsteps':2,'init-step':0,'tinit':0,'pcoupl':'no','refcoord-scaling':'no','continuation':'yes','gen-vel':'no','nstcalcenergy':1,'nstenergy':1,'nstlog':1,'nstxout':1,'nstvout':1,'nstfout':1,'nstxout-compressed':0,'lambda-dynamics-calibration':'yes'};column=0
for line in text.splitlines():
 m=re.match(r'(lambda-dynamics-atom-set\d+-initial-lambda)\s*=\s*([^;]+)',line.strip())
 if m:
  n=len(m.group(2).split());settings[m.group(1)]=' '.join(format(x,'.9g') for x in state['coordinates'][column:column+n]);column+=n
assert column==82
for k,v in settings.items():
 pattern=r'(?m)^\s*'+''.join('[-_]' if c in '-_' else re.escape(c) for c in k)+r'\s*=.*$';line=k+' = '+str(v);text=re.sub(pattern,line,text) if re.search(pattern,text) else text+'\n'+line+'\n'
(D/'conditional_force_test.mdp').write_text(text)
def run(label,args,folder,env):
 p=subprocess.run([str(G),*args],cwd=folder,env=env,capture_output=True,text=True,timeout=120);(folder/(label+'.stdout.log')).write_text(p.stdout+p.stderr)
 print(label,p.returncode,flush=True)
 if p.returncode:print(p.stdout[-2000:]+p.stderr[-7000:],flush=True);raise SystemExit(p.returncode)
run('grompp',['grompp','-f','conditional_force_test.mdp','-c',str(S/'npt.gro'),'-t',str(R/'software_validation/cph_gamd_precision_transfer/pH6_0_npt_state.trr'),'-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','conditional_force_test.tpr'],D,E)
trajectories={};nativeEnergy=None
for name in ['baseline','zero_boost','nonzero_boost']:
 W=D/name;W.mkdir(exist_ok=True);env=E.copy()
 if name!='baseline':
  env['LD_PRELOAD']=str(LIB);env['SCI_CPH_GAMD_FIXED_TEST']='1'
  threshold=0. if name=='zero_boost' else nativeEnergy+1000.;spring=0. if name=='zero_boost' else .0002
  (W/'cph-gamd-fixed-test.in').write_text(f'FIXED_TORSION_TEST_V1 {threshold:.17g} {spring:.17g}\n')
 run(name,['mdrun','-s',str(D/'conditional_force_test.tpr'),'-deffnm','probe','-ntmpi','1','-ntomp','4','-pin','off'],W,env)
 with TRRReader(str(W/'probe.trr')) as reader:
  trajectories[name]=[(np.array(t.positions,dtype=np.float64),np.array(t.forces,dtype=np.float64)) for t in reader]
 if name!='baseline':
  records=list(csv.DictReader((W/'cph-gamd-fixed-evaluations.csv').open()));assert len(records)>0
  if name=='zero_boost':nativeEnergy=float(records[0]['torsion_energy_kJ_mol'])
a=trajectories['baseline'];b=trajectories['zero_boost'];c=trajectories['nonzero_boost'];assert len(a)==len(b)==len(c)==3
zero_force_error=max(float(np.max(np.abs(x[1]-y[1]))) for x,y in zip(a,b));zero_position_error=max(float(np.max(np.abs(x[0]-y[0]))) for x,y in zip(a,b));nonzero_difference=float(np.max(np.abs(a[0][1]-c[0][1])))
assert zero_force_error<1e-5 and zero_position_error<1e-6;assert nonzero_difference>1e-3
records=list(csv.DictReader((D/'nonzero_boost/cph-gamd-fixed-evaluations.csv').open()));assert all(float(r['boost_kJ_mol'])>0 and 0<float(r['torsion_force_scale'])<1 for r in records)
result={'native_W1_test_executed':True,'pH':6.0,'prepared_model':'Same fixed W1; copied end-of-NPT state','physical_steps_per_case':2,'timestep_fs':2,'lambda_coordinates':82,'lambda_behavior':'Explicitly frozen for conditional-force regression; active CpH coupling not yet validated','zero_boost_max_force_difference_kJ_mol_A':zero_force_error,'zero_boost_max_position_difference_A':zero_position_error,'nonzero_boost_max_initial_force_difference_kJ_mol_A':nonzero_difference,'native_torsion_energy_kJ_mol':nativeEnergy,'nonzero_boost_initial_kJ_mol':float(records[0]['boost_kJ_mol']),'nonzero_force_scale_initial':float(records[0]['torsion_force_scale']),'production':False,'production_gate_open':False,'remaining_checks':['finite-difference native force correction','virial/pressure consistency','active CpH dynamics and lambda independence','restart/reweighting synchronization','adaptive GaMD statistics and freeze','temperature/titration calibration and independent sampling validation']}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
