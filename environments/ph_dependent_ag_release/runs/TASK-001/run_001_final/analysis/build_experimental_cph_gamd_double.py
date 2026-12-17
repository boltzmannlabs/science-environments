"""Compile a test-only interposition module without modifying installed sources."""
from pathlib import Path
import shlex,subprocess,json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_double';S=R/'tooling/gromacs_cph_double_source'
flags=(R/'tooling/gromacs_cph_double_build_fixed/src/gromacs/CMakeFiles/libgromacs.dir/flags.make').read_text()
inc=shlex.split(next(line.split('=',1)[1] for line in flags.splitlines() if line.startswith('CXX_INCLUDES =')))
lib=R/'tooling/gromacs_cph_double_install/lib'
cmd=['/usr/bin/g++-13','-std=c++17','-O2','-fPIC','-shared','-fopenmp','-DGMX_DOUBLE=1','-DHAVE_CONFIG_H',*inc,'-I'+str(S/'src/gromacs/listed_forces'),str(D/'listed_forces_overlay.cpp'),'-L'+str(lib),'-lgromacs_d','-Wl,-rpath,'+str(lib),'-o',str(D/'libcph_gamd_fixed_test.so')]
p=subprocess.run(cmd,capture_output=True,text=True);(D/'build.stdout.log').write_text(p.stdout+p.stderr)
(D/'build.json').write_text(json.dumps({'command':cmd,'returncode':p.returncode,'scope':'Experimental fixed-parameter CPU force tests only; not a production engine','original_source_sha256':hashlib.sha256((S/'src/gromacs/listed_forces/listed_forces.cpp').read_bytes()).hexdigest()},indent=2)+'\n');print(p.stdout,p.stderr);raise SystemExit(p.returncode)
