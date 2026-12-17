"""Native 64-bit fixture tests; retain all previous failed comparisons.
No sampling run: evaluates a reference W1 frame and prescribed perturbations.
"""
from pathlib import Path
import csv,json,os,subprocess
import numpy as np
from MDAnalysis.coordinates.TRR import TRRReader
R=Path(__file__).resolve().parents[1];P=R/'software_validation/cph_gamd_fixed_probe_double';OLD=R/'software_validation/cph_gamd_native_gradients_double';V=R/'software_validation/cph_gamd_unconstrained_virial_double';D=R/'software_validation/cph_gamd_exact_trr_gradients_double';D.mkdir(exist_ok=True)
assert not (D/'verification.json').exists()
G=R/'tooling/gromacs_cph_double_install/bin/gmx_d';LIB=R/'tooling/experimental_cph_gamd_double/libcph_gamd_fixed_test.so';writer=R/'tooling/experimental_cph_gamd_double/native_double_trr_fixtures'
E=os.environ.copy();E.update(OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
old=json.loads((OLD/'fixtures.json').read_text());fixtures=old[:49];plan=['R 0 0 0']
for f in fixtures[1:]:plan.append(f"C {f['atom']} {f['dimension']} {f['sign']*f['delta_A']*.1:.17g}")
strains={}
for a,b in [(0,0),(1,1),(2,2),(1,0),(2,0),(2,1)]:
 epsilons=[-.001,.001] if a==b else [-.001,-.0005,-.00025]
 strains[a,b]={}
 for epsilon in epsilons:
  strains[a,b][epsilon]=len(fixtures);fixtures.append({'kind':'strain','a':a,'b':b,'epsilon':epsilon});plan.append(f'S {a} {b} {epsilon:.17g}')
(D/'plan.tsv').write_text('\n'.join(plan)+'\n');(D/'fixtures.json').write_text(json.dumps(fixtures,indent=2)+'\n')
p=subprocess.run([str(writer),str(P/'baseline/probe.trr'),str(D/'plan.tsv'),str(D/'fixtures.trr')],capture_output=True,text=True,check=True);metadata=json.loads(p.stdout);assert metadata['real_bytes']==8 and metadata['frames']==len(fixtures);(D/'writer_verification.json').write_text(json.dumps(metadata,indent=2)+'\n')
source_record=json.loads((P/'verification.json').read_text());threshold=source_record['native_torsion_energy_kJ_mol']+1000.;spring=.0002
forces={}
for name in ['baseline','biased']:
 W=D/name;W.mkdir(exist_ok=True);env=E.copy()
 if name=='biased':env.update(LD_PRELOAD=str(LIB),SCI_CPH_GAMD_FIXED_TEST='1');(W/'cph-gamd-fixed-test.in').write_text(f'FIXED_TORSION_TEST_V1 {threshold:.17g} {spring:.17g}\n')
 command=[str(G),'mdrun','-s',str(P/'conditional_force_test.tpr'),'-rerun',str(D/'fixtures.trr'),'-deffnm','rerun','-ntmpi','1','-ntomp','4','-pin','off']
 p=subprocess.run(command,cwd=W,env=env,capture_output=True,text=True,timeout=240);(W/'rerun.stdout.log').write_text(p.stdout+p.stderr);print(name,p.returncode,flush=True)
 if p.returncode:print(p.stderr[-8000:],flush=True);raise SystemExit(p.returncode)
 with TRRReader(str(W/'rerun.trr')) as reader:assert len(reader)==len(fixtures);forces[name]=reader[0].forces.copy().astype(np.float64)
records=list(csv.DictReader((D/'biased/cph-gamd-fixed-evaluations.csv').open()));assert len(records)==len(fixtures)
reference_record=next(csv.DictReader((P/'nonzero_boost/cph-gamd-fixed-evaluations.csv').open()));virial_reference=next(csv.DictReader((V/'biased/cph-gamd-fixed-evaluations.csv').open()))
assert records[0]['coordinate_fnv64']==reference_record['coordinate_fnv64']==virial_reference['coordinate_fnv64'],'Force and stress comparisons must refer to bit-identical coordinates'
assert abs(float(records[0]['torsion_energy_kJ_mol'])-float(reference_record['torsion_energy_kJ_mol']))<1e-9
boost=np.array([float(r['boost_kJ_mol']) for r in records]);df=forces['biased']-forces['baseline'];cartesian=[]
for i in range(1,49,2):
 f=fixtures[i];fd=-(boost[i+1]-boost[i])/(2*f['delta_A']);value=float(df[f['atom'],f['dimension']]);tol=.15+.015*abs(fd);cartesian.append({'key':f['key'],'dimension':f['dimension'],'force_correction_kJ_mol_A':value,'finite_difference_kJ_mol_A':float(fd),'error':float(abs(value-fd)),'tolerance':float(tol),'met':bool(abs(value-fd)<=tol)})
terms=json.loads((V/'direct_virial_verification.json').read_text())['native_energy_terms'];stress=[]
for (a,b),indices in strains.items():
 field='Vir-'+'XYZ'[a]+'XYZ'[b];actual=2*(terms['biased'][field]-terms['baseline'][field])
 if a==b:fd=(boost[indices[.001]]-boost[indices[-.001]])/.002;convergence=None
 else:
  coarse=(3*boost[0]-4*boost[indices[-.0005]]+boost[indices[-.001]])/.001
  fd=(3*boost[0]-4*boost[indices[-.00025]]+boost[indices[-.0005]])/.0005;convergence=float(abs(coarse-fd))
 tol=.5+.02*abs(fd);stress.append({'component':field,'twice_native_virial_difference_kJ_mol':actual,'finite_difference_kJ_mol':float(fd),'error':float(abs(actual-fd)),'original_tolerance':float(tol),'negative_shear_stencil_halving_difference':convergence,'met':bool(abs(actual-fd)<=tol)})
result={'native_fixture_metadata':metadata,'reference_coordinates_bit_identical_to_MD_and_virial_tests':True,'writer_uses_native_double_precision_positions_and_full_box_vectors':True,'no_MD_or_expected_outcome_data_generated':True,'Cartesian_checks':cartesian,'stress_checks':stress,'all_Cartesian_checks_met':all(x['met'] for x in cartesian),'all_stress_checks_met':all(x['met'] for x in stress),'previous_failed_reports_preserved':True,'production_gate_open':False,'still_not_validated':['Active protonation/GaMD dynamics','Native step/frame/bias synchronization and restart','GaMD adaptation/freeze and reweighting/Gaussianity','Production physical/titration acceptance']}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='Cartesian_checks'},indent=2));assert result['all_Cartesian_checks_met'] and result['all_stress_checks_met']
