"""Fix fixture atom labels by copying native names; preserve failed GRO inputs."""
from pathlib import Path
import os,shutil,subprocess,json
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_wrap_precision_audit';S=R/'equilibration/matched_cph_1ns/pH6.0/npt.gro';native=S.read_text().splitlines();assert int(native[1])==84956
for label in ['full','resumed']:
 p=D/(label+'.gro');lines=p.read_text().splitlines();assert int(lines[1])==84956;shutil.copy2(p,D/(label+'_placeholder_atom_names.gro'))
 for i in range(2,84958):lines[i]=native[i][:20]+lines[i][20:]
 p.write_text('\n'.join(lines)+'\n')
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
for precision in ['single','double']:
 G=R/('tooling/gromacs_cph_restart_diagnostic_install/bin/gmx' if precision=='single' else 'tooling/gromacs_cph_double_install/bin/gmx_d')
 cmd=[str(G),'grompp','-f','frozen.mdp','-c','full.gro','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o',precision+'.tpr'];p=subprocess.run(cmd,cwd=D,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180);(D/(precision+'_grompp_atom_labels_corrected.stdout.log')).write_text(p.stdout);print(precision,p.returncode,flush=True);assert p.returncode==0
(D/'fixtures.json').write_text(json.dumps({'source':'Native pH 6.0 checkpoint seam positions/lambda traces; float32 positions written to 9-decimal-nm GRO','atom_names':'Copied matching native NPT GRO labels without changing atom order or positions','box':'Seam XTC cell, not native full-precision cell','lambda':'82 same recorded values; fixed using calibration mode, no dynamics','representations':['full','resumed'],'tpr':['single.tpr','double.tpr'],'production_gate_open':False},indent=2)+'\n')
