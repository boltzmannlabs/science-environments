"""Compare same fixed seam representations in single/double conditional reruns."""
from pathlib import Path
import json,os,shutil,subprocess,sys
import numpy as np
from MDAnalysis.coordinates.TRR import TRRReader
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_gamd_wrap_precision_audit';results={};env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
for precision in ['single','double']:
 G=R/('tooling/gromacs_cph_restart_diagnostic_install/bin/gmx' if precision=='single' else 'tooling/gromacs_cph_double_install/bin/gmx_d');forces={};coords={}
 for rep in ['full','resumed']:
  W=D/(precision+'_'+rep);assert not W.exists();W.mkdir();cmd=[str(G),'mdrun','-s',str(D/(precision+'.tpr')),'-rerun',str(D/(rep+'.gro')),'-deffnm','eval','-ntmpi','1','-ntomp','1','-pin','off','-reprod','-notunepme']
  args=[sys.executable,str(R/'analysis/run_resource_guarded.py'),'--log',str(W/'eval.stdout.log'),'--seconds','300','--',*cmd]
  with (W/'supervisor.log').open('w') as f:p=subprocess.run(args,cwd=W,env=env,stdout=f,stderr=subprocess.STDOUT)
  if p.returncode:raise RuntimeError(f'{precision} {rep} mdrun exit {p.returncode}')
  with TRRReader(str(W/'eval.trr'),convert_units=False) as trr:
   frame=trr[0];forces[rep]=frame.forces.copy().astype(float);coords[rep]=frame.positions.copy().astype(float)
  assert forces[rep].shape==(84956,3) and np.isfinite(forces[rep]).all()
 diff=forces['resumed']-forces['full'];n=np.linalg.norm(diff,axis=1)
 results[precision]={'atom_force_difference_RMS_kJ_mol_nm':float(np.sqrt(np.mean(n*n))),'max_force_component_difference_kJ_mol_nm':float(np.abs(diff).max()),'max_force_vector_difference_kJ_mol_nm':float(n.max()),'max_atom_index_zero_based':int(n.argmax()),'output_reader_precision':'MDAnalysis TRR reader may downcast doubles; force extraction is therefore not proof of 64-bit force serialization','coordinates_and_CpH':'same frozen lambda values and source float32-equivalent seam coordinates, different periodic representations','bias':'No GaMD overlay; baseline physical force only'}
out={'scope':'Zero-step conditional fixed-CpH native reruns; not active CpH/GaMD restart','cases':results,'important_limitations':['Serialized float32 starting positions and seam XTC box are retained, so double arithmetic cannot undo their existing periodic-wrapping error.','Rerun preprocessing may wrap coordinates and produce different neighbour-list ordering; verify native trajectory force and coordinate logs before attributing differences to physical representation.','No statistical or production qualification.'],'production_gate_open':False}
(D/'force_precision_comparison.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
