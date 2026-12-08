"""Rebuild corrected separate virial-force snapshot instrumentation."""
from pathlib import Path
import subprocess,sys,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_component_diagnostic';B=R/'tooling/gromacs_cph_component_diagnostic_build';S=R/'tooling/gromacs_cph_component_diagnostic_source/src/gromacs/mdlib/sim_util.cpp'
for label,cmd in [('virial_buffer_rebuild',['cmake','--build',str(B),'--target','gmx','--parallel','6']),('virial_buffer_install',['cmake','--install',str(B)])]:
 args=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(D/(label+'.stdout.log')),'--seconds','900','--',*cmd]
 with (D/(label+'.supervisor.log')).open('w') as f:p=subprocess.run(args,cwd=D,stdout=f,stderr=subprocess.STDOUT)
 if p.returncode:raise RuntimeError(label+' failed; see log')
(D/'virial_buffer_build_verification.json').write_text(json.dumps({'source_sha256':hashlib.sha256(S.read_bytes()).hexdigest(),'production_gate_open':False},indent=2)+'\n')
