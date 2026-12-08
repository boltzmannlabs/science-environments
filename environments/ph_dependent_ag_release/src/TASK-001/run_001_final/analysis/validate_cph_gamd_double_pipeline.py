"""Persistent, resource-guarded diagnostic build; never launches production."""
from pathlib import Path
import datetime,fcntl,hashlib,json,os,subprocess,sys,traceback,argparse
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_double';D.mkdir(exist_ok=True);PY=sys.executable
parser=argparse.ArgumentParser();parser.add_argument('--resume-native-tests',action='store_true');options=parser.parse_args()
state={'kind':'Experimental double-precision coupling validation','production_gate_open':False,'production_ns':0,'pid':os.getpid()}
def status(**kw):
 state.update(kw,utc=datetime.datetime.now(datetime.timezone.utc).isoformat());p=D/'status.json';t=D/'status.tmp';t.write_text(json.dumps(state,indent=2)+'\n');t.replace(p);print(json.dumps(state),flush=True)
def guarded(name,args):
 status(phase=name,state='RUNNING_OR_RESOURCE_WAIT')
 command=[PY,str(R/'analysis/run_resource_guarded.py'),'--log',str(D/(name+'.stdout.log')),'--seconds',str(7*24*3600),'--',*map(str,args)]
 with (D/(name+'.supervisor.log')).open('w') as output:p=subprocess.run(command,cwd=D,stdout=output,stderr=subprocess.STDOUT)
 if p.returncode:raise RuntimeError(f'{name} exited {p.returncode}; see {D/(name+".stdout.log")}')
def diagnostic(name,script):
 status(phase=name,state='RUNNING_DIAGNOSTIC')
 with (D/(name+'.stdout.log')).open('w') as output:p=subprocess.run([PY,str(R/'analysis'/script)],cwd=R,stdout=output,stderr=subprocess.STDOUT)
 return p.returncode
try:
 lock=(D/'execution.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 scripts=['build_experimental_cph_gamd_double.py','test_cph_gamd_kernel_double.py','probe_native_cph_gamd_overlay_double.py','test_native_cph_gamd_gradients_double.py','test_cph_gamd_unconstrained_virial_double.py']
 (D/'frozen_test_scripts.json').write_text(json.dumps({name:hashlib.sha256((R/'analysis'/name).read_bytes()).hexdigest() for name in scripts},indent=2)+'\n')
 source=R/'tooling/gromacs_cph_double_source';build=R/'tooling/gromacs_cph_double_build_fixed';install=R/'tooling/gromacs_cph_double_install'
 if not options.resume_native_tests:
  guarded('configure',['cmake','-S',source,'-B',build,'-DCMAKE_INSTALL_PREFIX='+str(install),'-DCMAKE_C_COMPILER=/usr/bin/gcc-13','-DCMAKE_CXX_COMPILER=/usr/bin/g++-13','-DCMAKE_PREFIX_PATH=<original python environment>','-DGMX_DOUBLE=ON','-DGMX_GPU=OFF','-DGMX_MPI=OFF','-DGMX_OPENMP=ON','-DGMX_FFT_LIBRARY=fftw3','-DGMXAPI=OFF','-DGMX_INSTALL_NBLIB_API=OFF','-DGMX_BUILD_UNITTESTS=ON','-DREGRESSIONTEST_DOWNLOAD=OFF','-DGMX_COMPILER_WARNINGS=OFF'])
  guarded('build',['cmake','--build',build,'--target','gmx','--parallel','6'])
  guarded('install',['cmake','--install',build])
  assert (install/'bin/gmx_d').is_file() and (install/'lib/libgromacs_d.so').exists()
  guarded('version',[install/'bin/gmx_d','--version'])
 else:
  tested=json.loads((D/'kernel_validation.json').read_text());assert tested['compiled_shared_library_loaded'] and tested['library_sha256']==hashlib.sha256((D/'libcph_gamd_fixed_test.so').read_bytes()).hexdigest()
  assert (install/'bin/gmx_d').is_file() and (install/'lib/libgromacs_d.so').exists()
 for name,script in [('overlay_build',scripts[0]),('kernel',scripts[1]),('native_probe',scripts[2])]:
  if options.resume_native_tests and name in ['overlay_build','kernel']:continue
  rc=diagnostic(name,script)
  if rc:raise RuntimeError(f'{name} diagnostic exited {rc}; inspect its stdout log')
 rc=diagnostic('native_gradients',scripts[3])
 grad=json.loads((R/'software_validation/cph_gamd_native_gradients_double/verification.json').read_text())
 if rc not in [0,1] or not grad['all_coordinate_checks_met']:raise RuntimeError('Native Cartesian derivative diagnostic did not meet criteria')
 status(phase='native_gradients_reviewed',state='CONTINUING_DIAGNOSTIC_ONLY',original_context_virial_checks_met=grad['all_virial_checks_met'],original_context_exit_code=rc)
 rc=diagnostic('unconstrained_virial',scripts[4])
 if rc:raise RuntimeError('Double-precision unconstrained virial diagnostic did not meet declared criteria; production remains blocked')
 v=json.loads((R/'software_validation/cph_gamd_unconstrained_virial_double/verification.json').read_text());assert v['all_declared_unconstrained_virial_checks_met']
 status(state='DIAGNOSTIC_SEQUENCE_FINISHED',phase='DOUBLE_PRECISION_TESTS_FINISHED',remaining=['Active CpH/GaMD dynamics and charge/torsion independence','Step/frame/bias synchronization and restart','Adaptive statistics, freeze and reweighting/Gaussianity validation','Physical/titration calibration and production-model acceptance'],production_gate_open=False)
except Exception as error:
 (D/'failure_traceback.log').write_text(traceback.format_exc());status(state='STOPPED_ON_RECORDED_FAILURE',error=str(error),production_gate_open=False);raise
