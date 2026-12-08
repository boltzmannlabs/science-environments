"""Run four zero-step double precision fixed-CpH controls on exact-wrap fixtures."""
from pathlib import Path
import csv,hashlib,json,os,subprocess,sys
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_exact_wrap_control';P=R/'software_validation/cph_gamd_wrap_precision_audit';G=R/'tooling/gromacs_cph_double_install/bin/gmx_d';L=R/'tooling/experimental_cph_gamd_double/libcph_gamd_fixed_test.so';check=R/'tooling/experimental_cph_gamd_double/native_compare_trr';env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1');threshold=json.loads((R/'software_validation/cph_gamd_fixed_probe_double/verification.json').read_text())['native_torsion_energy_kJ_mol']+1000;spring=.0002
results={}
for case in ['baseline','biased']:
 for rep in ['reference','translated']:
  W=D/(case+'_'+rep);assert not W.exists();W.mkdir();e=env.copy()
  if case=='biased':e.update(LD_PRELOAD=str(L),SCI_CPH_GAMD_FIXED_TEST='1');(W/'cph-gamd-fixed-test.in').write_text(f'FIXED_TORSION_TEST_V1 {threshold:.17g} {spring:.17g}\n')
  cmd=[str(G),'mdrun','-s',str(P/'double.tpr'),'-rerun',str(D/(rep+'.trr')),'-deffnm','eval','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme'];args=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(W/'eval.stdout.log'),'--seconds','300','--',*cmd]
  with (W/'supervisor.log').open('w') as f:p=subprocess.run(args,cwd=W,env=e,stdout=f,stderr=subprocess.STDOUT)
  assert p.returncode==0,(case,rep,p.returncode)
  if case=='biased':
   rows=list(csv.DictReader((W/'cph-gamd-fixed-evaluations.csv').open()));assert len(rows)==1;results[rep+'_bias']=rows[0]
 def comp(a,b):
  p=subprocess.run([str(check),str(a),str(b)],capture_output=True,text=True,check=True);return json.loads(p.stdout)
 results[case+'_representation']=comp(D/(case+'_reference')/'eval.trr',D/(case+'_translated')/'eval.trr')
results['reference_bias_effect']=comp(D/'baseline_reference/eval.trr',D/'biased_reference/eval.trr');results['translated_bias_effect']=comp(D/'baseline_translated/eval.trr',D/'biased_translated/eval.trr')
for rep in ['reference','translated']:
 x=results[rep+'_bias'];assert float(x['boost_kJ_mol'])>0 and float(x['torsion_force_scale'])!=1
out={'scope':'Zero-step frozen-lambda double native force calculations on two verified 442-lattice-translation fixtures, with and without fixed test torsion GaMD. Not an active restart or production qualification.','fixtures':'fixture_verification.json','evaluation':results,'bias_parameters':{'threshold_kJ_mol':threshold,'spring_mol_per_kJ':spring,'origin':'previous fixed-bias test, not production-trained'},'limits':['Input fixture originates from conditional rerun and seam XTC box, not exact checkpoint native full-precision state.','Floating-point translation residual is verified; the periodic symmetry relation is only exact up to double roundoff.','Evaluation may wrap/reorder coordinates before force evaluation. No claim of active CpH restart equivalence.'],'production_gate_open':False}
(D/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
