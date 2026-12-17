"""Compile matched read-only GaMD force-component overlay."""
from pathlib import Path
import shlex,subprocess,json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_component_diagnostic';S=R/'tooling/gromacs_cph_component_diagnostic_source';B=R/'tooling/gromacs_cph_component_diagnostic_build';I=R/'tooling/gromacs_cph_component_diagnostic_install/lib'
flags=(B/'src/gromacs/CMakeFiles/libgromacs.dir/flags.make').read_text();incs=shlex.split(next(x.split('=',1)[1] for x in flags.splitlines() if x.startswith('CXX_INCLUDES =')))
cmd=['/usr/bin/g++-13','-std=c++17','-O2','-fPIC','-shared','-fopenmp','-DGMX_DOUBLE=0','-DHAVE_CONFIG_H',*incs,'-I'+str(S/'src/gromacs/listed_forces'),str(D/'listed_forces_overlay.cpp'),'-L'+str(I),'-lgromacs','-Wl,-rpath,'+str(I),'-o',str(D/'libcph_gamd_component.so')]
p=subprocess.run(cmd,capture_output=True,text=True);(D/'overlay_build.stdout.log').write_text(p.stdout+p.stderr);(D/'overlay_build.json').write_text(json.dumps({'command':cmd,'returncode':p.returncode,'production_gate_open':False},indent=2)+'\n');print(p.stdout+p.stderr);raise SystemExit(p.returncode)
