"""Build a native double TRR writer using the matching isolated headers/library."""
from pathlib import Path
import subprocess,shlex,json
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_double';B=R/'tooling/gromacs_cph_double_build_fixed';L=R/'tooling/gromacs_cph_double_install/lib'
flags=(B/'src/gromacs/CMakeFiles/libgromacs.dir/flags.make').read_text();inc=shlex.split(next(x.split('=',1)[1] for x in flags.splitlines() if x.startswith('CXX_INCLUDES =')))
command=['/usr/bin/g++-13','-std=c++17','-O2','-DGMX_DOUBLE=1','-DHAVE_CONFIG_H',*inc,str(D/'native_verify_wrap_trr.cpp'),'-L'+str(L),'-lgromacs_d','-Wl,-rpath,'+str(L),'-o',str(D/'native_verify_wrap_trr')]
p=subprocess.run(command,capture_output=True,text=True);(D/'native_verify_wrap_trr_build.log').write_text(p.stdout+p.stderr);(D/'native_verify_wrap_trr_build.json').write_text(json.dumps({'command':command,'exit_code':p.returncode},indent=2)+'\n');print(p.stdout,p.stderr);raise SystemExit(p.returncode)
