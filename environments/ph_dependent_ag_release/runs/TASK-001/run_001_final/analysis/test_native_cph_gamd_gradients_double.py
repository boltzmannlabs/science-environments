"""Native W1 finite-difference tests of the experimental torsional correction.
Coordinate/box perturbations are numerical fixtures, never production conformers.
"""
from pathlib import Path
import csv,json,os,re,subprocess
import numpy as np
import MDAnalysis as mda
from MDAnalysis.coordinates.TRR import TRRReader,TRRWriter
from MDAnalysis.lib.mdamath import triclinic_box
R=Path(__file__).resolve().parents[1];P=R/'software_validation/cph_gamd_fixed_probe_double';D=R/'software_validation/cph_gamd_native_gradients_double';D.mkdir(exist_ok=True);G=R/'tooling/gromacs_cph_double_install/bin/gmx_d';LIB=R/'tooling/experimental_cph_gamd_double/libcph_gamd_fixed_test.so'
assert not (D/'verification.json').exists(),'Do not rerun a completed validation'
E=os.environ.copy();E.update(OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
with TRRReader(str(P/'baseline/probe.trr')) as reader:
 ts=reader[0];reference=ts.positions.copy();box=ts.triclinic_dimensions.copy()
audit=json.loads((R/'software_validation/cph_w1_smoke/topology_identity_audit.json').read_text());resmap={(r['chain'],r['simulation_resnr']):r['polymer_position'] for r in audit['residue_map']};atoms={};offset=0
for ch in ['L','H']:
 section=None;count=0
 for line in (P/('topol_Protein_chain_'+ch+'.itp')).read_text().splitlines():
  line=line.split(';')[0].strip()
  if line.startswith('['):section=line.strip('[] ').strip();continue
  f=line.split()
  if section=='atoms' and f and not line.startswith('#'):atoms[ch,resmap[ch,int(f[2])],f[4]]=offset+int(f[0])-1;count+=1
 offset+=count
keys=[('H',108,'CA'),('H',108,'CB'),('L',89,'CA'),('L',89,'CB'),('L',91,'CA'),('L',91,'CB'),('H',63,'CA'),('L',124,'CA')]
assert all(k in atoms for k in keys)
fixtures=[{'kind':'reference'}];frames=[(reference.copy(),box.copy())]
h=.01;strain_step=.001
for key in keys:
 for dim in range(3):
  for sign in [-1,1]:
   positions=reference.copy();positions[atoms[key],dim]+=sign*h;frames.append((positions,box.copy()));fixtures.append({'kind':'coordinate','key':list(key),'atom':atoms[key],'dimension':dim,'sign':sign,'delta_A':h})
for a,b in [(0,0),(1,1),(2,2),(1,0),(2,0),(2,1)]:
 for sign in [-1,1]:
  transform=np.eye(3);transform[a,b]+=sign*strain_step;frames.append((reference@transform,box@transform));fixtures.append({'kind':'strain','a':a,'b':b,'sign':sign,'delta':strain_step})
u=mda.Universe.empty(len(reference),trajectory=True)
if not (D/'perturbed_frames.trr').exists():
 with TRRWriter(str(D/'perturbed_frames.trr'),n_atoms=len(reference)) as writer:
  for i,(positions,cell) in enumerate(frames):
   u.atoms.positions=positions;u.dimensions=triclinic_box(*cell);u.trajectory.ts.time=i*.002;u.trajectory.ts.data['step']=i;writer.write(u.atoms)
 (D/'fixtures.json').write_text(json.dumps(fixtures,indent=2)+'\n')
else:assert json.loads((D/'fixtures.json').read_text())==fixtures
initial=json.loads((P/'verification.json').read_text());threshold=initial['native_torsion_energy_kJ_mol']+1000.;spring=.0002
# Run exactly the same serialized frames through native baseline and overlay.
def run(label,args,W,env,stdin=None):
 p=subprocess.run([str(G),*args],cwd=W,env=env,input=stdin,capture_output=True,text=True,timeout=240);(W/(label+'.stdout.log')).write_text(p.stdout+p.stderr);print(label,p.returncode,flush=True)
 if p.returncode:print(p.stdout[-2000:]+p.stderr[-8000:],flush=True);raise SystemExit(p.returncode)
fields=['Pres-'+a+b for a in 'XYZ' for b in 'XYZ'];force={};pressure={};coordinates={}
for name in ['baseline','biased']:
 W=D/name;W.mkdir(exist_ok=True);env=E.copy()
 if name=='biased':
  env['LD_PRELOAD']=str(LIB);env['SCI_CPH_GAMD_FIXED_TEST']='1';(W/'cph-gamd-fixed-test.in').write_text(f'FIXED_TORSION_TEST_V1 {threshold:.17g} {spring:.17g}\n')
 if not ((W/'rerun.log').exists() and 'Finished mdrun' in (W/'rerun.log').read_text()):
  run(name,['mdrun','-s',str(P/'conditional_force_test.tpr'),'-rerun',str(D/'perturbed_frames.trr'),'-deffnm','rerun','-ntmpi','1','-ntomp','4','-pin','off'],W,env)
 with TRRReader(str(W/'rerun.trr')) as reader:
  force[name]=np.array([ts.forces.copy() for ts in reader]);reader.rewind();coordinates[name]=np.array([ts.positions.copy() for ts in reader])
 assert len(force[name])==len(fixtures)
 # Rerun does not emit pressure: compare the matching real-MD initial tensors.
 source=P/('baseline' if name=='baseline' else 'nonzero_boost')/'probe.edr'
 run('initial_md_pressure',['energy','-f',str(source),'-o','initial_md_pressure.xvg','-dp'],W,E,'\n'.join(fields)+'\n0\n')
 lines=(W/'initial_md_pressure.xvg').read_text().splitlines();legend={int(m.group(1)):m.group(2) for line in lines if (m:=re.search(r'@\s+s(\d+)\s+legend\s+"([^"]+)"',line))};values=np.array([[float(x) for x in line.split()] for line in lines if line.strip() and not line.startswith(('@','#'))]);pressure[name]={legend[i]:values[:,i+1] for i in legend}
records=list(csv.DictReader((D/'biased/cph-gamd-fixed-evaluations.csv').open()));assert len(records)==len(fixtures)
boost=np.array([float(r['boost_kJ_mol']) for r in records]);deltaforce=force['biased'][0]-force['baseline'][0]
checks=[]
for i in range(1,1+len(keys)*3*2,2):
 f=fixtures[i];a=f['atom'];dim=f['dimension'];actual_delta=float(coordinates['baseline'][i+1,a,dim]-coordinates['baseline'][i,a,dim]);fd=-(boost[i+1]-boost[i])/actual_delta;observed=float(deltaforce[a,dim]);error=abs(observed-fd);tolerance=.15+.015*abs(fd);checks.append({'key':f['key'],'dimension':dim,'native_force_correction_kJ_mol_A':observed,'finite_difference_kJ_mol_A':fd,'absolute_error':error,'tolerance':tolerance,'met':bool(error<=tolerance)})
units=(R/'tooling/gromacs_cph_source/gromacs-constantph/src/gromacs/math/units.h').read_text();constants={key:float(re.search(r'#define '+key+r'\s+\(([^)]+)\)',units).group(1)) for key in ['AMU','NANO','PICO']};presfac=1/(1e5*constants['NANO']*constants['PICO']**2/constants['AMU']);volume_nm3=float(np.linalg.det(box*.1));stress=[]
for i in range(1+len(keys)*3*2,len(fixtures),2):
 f=fixtures[i];a=f['a'];b=f['b'];field='Pres-'+'XYZ'[a]+'XYZ'[b];observed=-volume_nm3/presfac*(pressure['biased'][field][0]-pressure['baseline'][field][0]);fd=(boost[i+1]-boost[i])/(2*strain_step);error=abs(observed-fd);tol=.5+.02*abs(fd);stress.append({'component':field,'native_pressure_predicted_derivative_kJ_mol':observed,'finite_difference_strain_derivative_kJ_mol':fd,'absolute_error':error,'tolerance':tol,'met':bool(error<=tol)})
result={'native_frames_evaluated_per_path':len(fixtures),'fixture_scope':'Conditional-force numerical tests on copies of one W1 frame; no new sequence or production conformer','coordinate_checks':checks,'strain_virial_checks':stress,'all_coordinate_checks_met':all(r['met'] for r in checks),'all_virial_checks_met':all(r['met'] for r in stress),'precision_policy':'Single-precision native energies and coordinates; declared absolute plus relative tolerances for finite differences, not exact arithmetic','production_gate_open':False}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));assert result['all_coordinate_checks_met'] and result['all_virial_checks_met'],'Native gradient/virial validation did not meet declared criteria'
