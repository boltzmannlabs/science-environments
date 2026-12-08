"""Build isolated read-only seam instrumentation; preserve all source originals."""
from pathlib import Path
import os,subprocess,sys,json
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_component_diagnostic';S=R/'tooling/gromacs_cph_component_diagnostic_source';B=R/'tooling/gromacs_cph_component_diagnostic_build';I=R/'tooling/gromacs_cph_component_diagnostic_install'
commands=[('configure',['cmake','-S',str(S),'-B',str(B),'-DCMAKE_INSTALL_PREFIX='+str(I),'-DCMAKE_C_COMPILER=/usr/bin/gcc-13','-DCMAKE_CXX_COMPILER=/usr/bin/g++-13','-DCMAKE_PREFIX_PATH=<original python environment>','-DGMX_DOUBLE=OFF','-DGMX_GPU=OFF','-DGMX_MPI=OFF','-DGMX_OPENMP=ON','-DGMX_FFT_LIBRARY=fftw3','-DGMXAPI=OFF','-DGMX_INSTALL_NBLIB_API=OFF','-DGMX_BUILD_UNITTESTS=ON','-DREGRESSIONTEST_DOWNLOAD=OFF','-DGMX_COMPILER_WARNINGS=OFF']),('build',['cmake','--build',str(B),'--target','gmx','--parallel','6']),('install',['cmake','--install',str(B)])]
for label,cmd in commands:
 print(label,flush=True);guard=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(D/(label+'.stdout.log')),'--seconds','1800','--',*cmd]
 with (D/(label+'.supervisor.log')).open('w') as f:p=subprocess.run(guard,cwd=D,stdout=f,stderr=subprocess.STDOUT)
 if p.returncode:raise RuntimeError(label+' failed: see '+str(D/(label+'.stdout.log')))
(D/'build_verification.json').write_text(json.dumps({'successful_commands':[x[0] for x in commands],'production_gate_open':False},indent=2)+'\n')
