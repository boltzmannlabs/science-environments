"""Build a metadata-qualified test engine, then exercise bounded live CpH/GaMD.
No enhanced equilibration or production is authorized by this driver.
"""
from pathlib import Path
import ctypes,datetime,fcntl,hashlib,json,os,subprocess,sys,traceback
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_live';D.mkdir(exist_ok=True);PY=sys.executable
state={'kind':'Experimental native-step live-CpH/GaMD diagnostics','production_gate_open':False,'production_ns':0,'pid':os.getpid()}
def update(**fields):
 state.update(fields,utc=datetime.datetime.now(datetime.timezone.utc).isoformat());tmp=D/'status.tmp';tmp.write_text(json.dumps(state,indent=2)+'\n');tmp.replace(D/'status.json');print(json.dumps(state),flush=True)
def guarded(name,command):
 update(phase=name,state='RUNNING_OR_RESOURCE_WAIT')
 args=[PY,str(R/'analysis/run_resource_guarded.py'),'--log',str(D/(name+'.stdout.log')),'--seconds',str(7*24*3600),'--',*map(str,command)]
 with (D/(name+'.supervisor.log')).open('w') as log:p=subprocess.run(args,cwd=D,stdout=log,stderr=subprocess.STDOUT)
 if p.returncode:raise RuntimeError(f'{name} exited {p.returncode}; see {D/(name+".stdout.log")}')
try:
 lock=(D/'execution.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 source=R/'tooling/gromacs_cph_live_source';build=R/'tooling/gromacs_cph_live_build';install=R/'tooling/gromacs_cph_live_install'
 provenance={'source_commit':'28807b1162cacd9dc797520bc509d12edca13d1a','modifications':'CpH EDR serialization storage typing; read-only native step/time fields and matching ABI marker. No constant-pH integration equation or physical parameter changed.','source_files':{p:hashlib.sha256((source/p).read_bytes()).hexdigest() for p in ['src/gromacs/applied_forces/constant_ph/constant_ph.cpp','src/gromacs/applied_forces/constant_ph/constant_ph.h','src/gromacs/mdtypes/forcerec.h','src/gromacs/mdlib/sim_util.cpp']},'probe_script_sha256':hashlib.sha256((R/'analysis/probe_active_cph_gamd_live.py').read_bytes()).hexdigest(),'production_gate_open':False}
 (D/'source_provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
 guarded('configure',['cmake','-S',source,'-B',build,'-DCMAKE_INSTALL_PREFIX='+str(install),'-DCMAKE_C_COMPILER=/usr/bin/gcc-13','-DCMAKE_CXX_COMPILER=/usr/bin/g++-13','-DCMAKE_PREFIX_PATH=<original python environment>','-DGMX_DOUBLE=OFF','-DGMX_GPU=OFF','-DGMX_MPI=OFF','-DGMX_OPENMP=ON','-DGMX_FFT_LIBRARY=fftw3','-DGMXAPI=OFF','-DGMX_INSTALL_NBLIB_API=OFF','-DGMX_BUILD_UNITTESTS=ON','-DREGRESSIONTEST_DOWNLOAD=OFF','-DGMX_COMPILER_WARNINGS=OFF'])
 guarded('build',['cmake','--build',build,'--target','gmx','--parallel','6'])
 guarded('install',['cmake','--install',build])
 guarded('version',[install/'bin/gmx','--version'])
 guarded('overlay_build',[PY,R/'analysis/build_experimental_cph_gamd_live.py'])
 library=ctypes.CDLL(str(D/'libcph_gamd_fixed_test.so'));marker=library.sci_cph_gamd_live_abi_marker;marker.restype=ctypes.c_char_p;assert marker()==b'SCI_CPH_GAMD_METADATA_1'
 update(phase='active_probes',state='RUNNING_DIAGNOSTIC')
 # The probe supervises each actual MD process itself; avoid nested pause supervisors.
 with (D/'active_probes.stdout.log').open('w') as log:
  active=subprocess.run([PY,str(R/'analysis/probe_active_cph_gamd_live.py')],cwd=R,stdout=log,stderr=subprocess.STDOUT)
 if active.returncode:raise RuntimeError(f'Active probe exited {active.returncode}; inspect active_probes.stdout.log')
 result=json.loads((R/'software_validation/cph_gamd_live_probe/verification.json').read_text());assert len(result['cases'])==2 and all(x['required_software_safety_screens_met'] for x in result['cases'])
 update(phase='BOUNDED_LIVE_PROBES_FINISHED',state='DIAGNOSTIC_SEQUENCE_FINISHED',production_gate_open=False,remaining=result['pending'])
except Exception as error:
 (D/'failure_traceback.log').write_text(traceback.format_exc());update(state='STOPPED_ON_RECORDED_FAILURE',error=str(error),production_gate_open=False);raise
