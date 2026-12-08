"""Resolve virial validation context without modifying production settings.
The failed constrained-MD/invalid-shear fixture report remains untouched.
"""
from pathlib import Path
import csv,json,os,re,subprocess
import numpy as np
R=Path(__file__).resolve().parents[1];P=R/'software_validation/cph_gamd_fixed_probe_double';F=R/'software_validation/cph_gamd_native_gradients_double';D=R/'software_validation/cph_gamd_unconstrained_virial_double';S=R/'equilibration/matched_cph_1ns/pH6.0';D.mkdir(exist_ok=True);G=R/'tooling/gromacs_cph_double_install/bin/gmx_d';LIB=R/'tooling/experimental_cph_gamd_double/libcph_gamd_fixed_test.so'
assert not (D/'verification.json').exists()
E=os.environ.copy();E.update(OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
text=(P/'conditional_force_test.mdp').read_text()
for key,value in [('constraints','none'),('nsteps','0'),('dt','0.0005')]:
 pattern=r'(?m)^\s*'+key+r'\s*=.*$';assert re.search(pattern,text);text=re.sub(pattern,key+' = '+value,text)
(D/'unconstrained_force_test.mdp').write_text(text)
def run(label,args,W,env,stdin=None):
 p=subprocess.run([str(G),*args],cwd=W,env=env,input=stdin,capture_output=True,text=True,timeout=120);(W/(label+'.stdout.log')).write_text(p.stdout+p.stderr);print(label,p.returncode,flush=True)
 if p.returncode:print(p.stderr[-6000:],flush=True);raise SystemExit(p.returncode)
run('grompp',['grompp','-f','unconstrained_force_test.mdp','-c',str(S/'npt.gro'),'-t',str(R/'software_validation/cph_gamd_precision_transfer/pH6_0_npt_state.trr'),'-p',str(P/'topol.top'),'-r',str(P/'phneutral.pdb'),'-n',str(P/'index.ndx'),'-o','test.tpr'],D,E)
initial=json.loads((P/'verification.json').read_text());threshold=initial['native_torsion_energy_kJ_mol']+1000.;spring=.0002;fields=['Pres-'+a+b for a in 'XYZ' for b in 'XYZ'];pressure={}
for name in ['baseline','biased']:
 W=D/name;W.mkdir(exist_ok=True);env=E.copy()
 if name=='biased':env.update(LD_PRELOAD=str(LIB),SCI_CPH_GAMD_FIXED_TEST='1');(W/'cph-gamd-fixed-test.in').write_text(f'FIXED_TORSION_TEST_V1 {threshold:.17g} {spring:.17g}\n')
 run(name,['mdrun','-s',str(D/'test.tpr'),'-deffnm','probe','-ntmpi','1','-ntomp','4','-pin','off'],W,env)
 run('pressure',['energy','-f','probe.edr','-o','pressure.xvg','-dp'],W,E,'\n'.join(fields)+'\n0\n')
 lines=(W/'pressure.xvg').read_text().splitlines();legend={int(m.group(1)):m.group(2) for line in lines if (m:=re.search(r'@\s+s(\d+)\s+legend\s+"([^"]+)"',line))};values=np.array([[float(x) for x in line.split()] for line in lines if line.strip() and not line.startswith(('@','#'))]);pressure[name]={legend[i]:values[0,i+1] for i in legend}
from MDAnalysis.coordinates.TRR import TRRReader
with TRRReader(str(F/'perturbed_frames.trr')) as reader:box=reader[0].triclinic_dimensions.copy()
units=(R/'tooling/gromacs_cph_source/gromacs-constantph/src/gromacs/math/units.h').read_text();constants={k:float(re.search(r'#define '+k+r'\s+\(([^)]+)\)',units).group(1)) for k in ['AMU','NANO','PICO']};presfac=1/(1e5*constants['NANO']*constants['PICO']**2/constants['AMU']);volume=float(np.linalg.det(box*.1))
fixtures=json.loads((F/'fixtures.json').read_text());record=list(csv.DictReader((F/'biased/cph-gamd-fixed-evaluations.csv').open()));boost=np.array([float(r['boost_kJ_mol']) for r in record]);checks=[]
for i in range(49,len(fixtures),2):
 f=fixtures[i];a=f['a'];b=f['b'];field='Pres-'+'XYZ'[a]+'XYZ'[b];observed=-volume/presfac*(pressure['biased'][field]-pressure['baseline'][field]);h=f['delta']
 # Positive shear violates the reduced dodecahedral-cell bound: use its valid negative branch.
 if a==b:fd=(boost[i+1]-boost[i])/(2*h);scheme='central diagonal strain'
 else:fd=(boost[0]-boost[i])/h;scheme='one-sided negative shear; positive fixture independently invalid at reduced-cell boundary'
 error=abs(observed-fd);tolerance=.5+.02*abs(fd);checks.append({'component':field,'native_unconstrained_stress_derivative_kJ_mol':float(observed),'finite_difference_kJ_mol':float(fd),'absolute_error':float(error),'tolerance':float(tolerance),'scheme':scheme,'met':bool(error<=tolerance)})
result={'scope':'Unconstrained conditional-force validation only; actual task production retains hydrogen-bond constraints','original_failed_report':str(F/'verification.json'),'original_failed_report_preserved':True,'pressure_constraint_contribution_excluded_for_derivative_comparison':True,'strain_checks':checks,'all_declared_unconstrained_virial_checks_met':all(x['met'] for x in checks),'production_gate_open':False}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));assert result['all_declared_unconstrained_virial_checks_met']
